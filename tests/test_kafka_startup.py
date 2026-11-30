"""Startup diagnostics and failure handling, separate from a real broker check."""
from pathlib import Path
import io
import json
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import URLError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from masar import kafka_local as kafka


class KafkaStartupTests(unittest.TestCase):
    def test_failed_distribution_has_bounded_local_diagnostic(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            with patch.object(kafka, '_listening', return_value=False), \
                    patch.object(kafka, 'prepare_kafka', side_effect=TimeoutError('transfer deadline')):
                with self.assertRaisesRegex(RuntimeError, 'Kafka failed at distribution'):
                    kafka.start_kafka(root)
            state = json.loads((root / 'outputs/_kafka_runtime/startup_diagnostic.json').read_text())
            self.assertEqual(state['failed_phase'], 'distribution')
            self.assertEqual(state['status'], 'FAILED')

    def test_failed_download_is_bounded_and_removes_partial_file(self):
        with tempfile.TemporaryDirectory() as folder:
            cache = Path(folder)
            with patch.dict(kafka.os.environ, {}, clear=True), \
                    patch.object(kafka.kafka_oci, "unpack_pinned_distribution", side_effect=URLError("offline")), \
                    patch.object(kafka.subprocess, 'run', return_value=subprocess.CompletedProcess([], 28, '', 'timed out')) as run:
                with self.assertRaisesRegex(RuntimeError, 'download failed'):
                    kafka.prepare_kafka(cache)
            self.assertEqual(run.call_args.kwargs['timeout'], 220)
            self.assertIn('--max-time', run.call_args.args[0])
            self.assertEqual(list(cache.iterdir()), [])


    def test_pinned_layer_is_cached_without_using_archive(self):
        def stage(staging):
            home = staging / "opt/kafka"
            for path in ("bin/kafka-server-start.sh", "bin/kafka-storage.sh", f"libs/kafka_2.13-{kafka.VERSION}.jar"):
                destination = home / path
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(b"fixture")
            return home

        with tempfile.TemporaryDirectory() as folder, \
                patch.dict(kafka.os.environ, {}, clear=True), \
                patch.object(kafka.platform, "system", return_value="Linux"), \
                patch.object(kafka.platform, "machine", return_value="x86_64"), \
                patch.object(kafka.kafka_oci, "unpack_pinned_distribution", side_effect=stage) as unpack, \
                patch.object(kafka.subprocess, "run") as archive_download:
            cache = Path(folder)
            home = kafka.prepare_kafka(cache)
            self.assertEqual(home.name, kafka.DISTRIBUTION)
            self.assertEqual((home / kafka.kafka_oci.MARKER).read_text().strip(), kafka.kafka_oci.LAYER_SHA256)
            self.assertEqual(kafka.prepare_kafka(cache), home)
            unpack.assert_called_once()
            archive_download.assert_not_called()

    def test_integrity_failure_does_not_install_or_retry_other_bytes(self):
        with tempfile.TemporaryDirectory() as folder, \
                patch.dict(kafka.os.environ, {}, clear=True), \
                patch.object(kafka.platform, "system", return_value="Linux"), \
                patch.object(kafka.platform, "machine", return_value="x86_64"), \
                patch.object(kafka.kafka_oci, "unpack_pinned_distribution", side_effect=ValueError("SHA-256 mismatch")), \
                patch.object(kafka.subprocess, "run") as archive_download:
            cache = Path(folder)
            with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
                kafka.prepare_kafka(cache)
            self.assertEqual(list(cache.iterdir()), [])
            archive_download.assert_not_called()

    def test_layer_unpack_ignores_container_paths_and_rejects_escape(self):
        for unexpected in (False, True):
            def stage_tar(path):
                names = ["var/test", "opt/kafka/bin/run.sh"]
                if unexpected:
                    names.append("opt/kafka/../../outside")
                with tarfile.open(path, "w:gz") as bundle:
                    for name in names:
                        member = tarfile.TarInfo(name)
                        member.size = 3
                        bundle.addfile(member, io.BytesIO(b"foo"))
            with self.subTest(unexpected=unexpected), tempfile.TemporaryDirectory() as folder, \
                    patch.object(kafka.kafka_oci, "_download_layer", side_effect=stage_tar):
                staging = Path(folder)
                if unexpected:
                    with self.assertRaisesRegex(ValueError, "Unexpected entry"):
                        kafka.kafka_oci.unpack_pinned_distribution(staging)
                    self.assertFalse((staging / "outside").exists())
                else:
                    home = kafka.kafka_oci.unpack_pinned_distribution(staging)
                    self.assertEqual((home / "bin/run.sh").read_bytes(), b"foo")
                    self.assertFalse((staging / "var").exists())
