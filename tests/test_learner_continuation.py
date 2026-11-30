"""Orchestration checks using synthetic states, not engine evidence."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from masar import colab


class ContinuationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / 'Masar'
        (self.root / 'outputs').mkdir(parents=True)
        (self.root / 'student').mkdir()
        (self.root / 'course.json').write_text('{}')
        self.note = self.root / 'student/my-note.md'
        self.note.write_text('unsaved work')
        self.pointer = self.root / 'outputs/day01_bronze_success.json'
        self.pointer.write_text('older Bronze')
        self.backup = Path(self.tmp.name) / 'day03_handoff.zip'
        self.backup.touch()

    def test_valid_previous_stage_preserves_newer_local_notes(self):
        with patch.object(colab, '_check_previous_day', return_value=self.root / 'work') as validator, \
                patch.object(colab, 'restore_handoff') as restore:
            root, _, report = colab.prepare_continuation(self.root, 4, archive_path=self.backup)
        self.assertEqual(root, self.root)
        validator.assert_called_once_with(self.root, 3)
        restore.assert_not_called()
        self.assertEqual(report['status'], 'REUSED_VERIFIED_LOCAL_STATE')
        self.assertEqual(self.note.read_text(), 'unsaved work')

    def test_stale_bronze_pointer_does_not_hide_day_three_archive(self):
        checked = []
        def validate(root, day):
            checked.append((root, day))
            if root == self.root:
                raise FileNotFoundError('day03 reports missing')
            self.assertFalse((root / 'student/my-note.md').exists())
            return root / 'restored-work'

        with patch.object(colab, '_check_previous_day', side_effect=validate), \
                patch.object(colab, 'restore_handoff', return_value={'files_created': 42}) as restore:
            root, work, report = colab.prepare_continuation(self.root, 4, archive_path=self.backup)
        self.assertNotEqual(root, self.root)
        self.assertEqual(work.parent, root)
        self.assertEqual(checked, [(self.root, 3), (root, 3)])
        restore.assert_called_once_with(root, self.backup, expected_day=3)
        self.assertEqual(report['status'], 'RESTORED_IN_SEPARATE_WORKSPACE')
        self.assertEqual(self.pointer.read_text(), 'older Bronze')
        self.assertEqual(self.note.read_text(), 'unsaved work')

    def test_wrong_or_incomplete_archive_cannot_advance(self):
        with patch.object(colab, '_check_previous_day', side_effect=ValueError('checks missing')), \
                patch.object(colab, 'restore_handoff', return_value={'files_created': 10}):
            with self.assertRaisesRegex(RuntimeError, 'did not confirm completion of Day 3'):
                colab.prepare_continuation(self.root, 4, archive_path=self.backup)
        self.assertFalse(list(self.root.parent.glob('masar-resume-*')))
        self.assertEqual(self.note.read_text(), 'unsaved work')

    def test_no_archive_explains_exact_previous_day(self):
        with patch.object(colab, '_check_previous_day', side_effect=FileNotFoundError('reports missing')):
            with self.assertRaisesRegex(RuntimeError, 'day04_handoff.zip'):
                colab.prepare_continuation(self.root, 5)
        self.assertEqual(self.note.read_text(), 'unsaved work')
