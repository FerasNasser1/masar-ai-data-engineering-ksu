"""Small native Kafka KRaft process for the interactive Day 4 classroom lab.

The broker binds to loopback only. Its storage is deliberately not a cross-VM
checkpoint. A fresh VM starts a new lab topic and query from the Day 3 state.
"""
from __future__ import annotations
import hashlib
import json
import os
import platform
from pathlib import Path
import re
import shutil
import signal
import socket
import subprocess
import tarfile
import tempfile
import time
from urllib.error import URLError

from masar import kafka_oci
from masar.workspace import write_json

VERSION = "4.0.2"
DISTRIBUTION = f"kafka_2.13-{VERSION}"
ARCHIVE_URL = f"https://archive.apache.org/dist/kafka/{VERSION}/{DISTRIBUTION}.tgz"
# Apache's published checksum for the pinned distribution (see ARCHIVE_URL + ".sha512").
ARCHIVE_SHA512 = ("b854b5ee761f04f8bd27f18576590cd54f4890d5dc103818f3db23c1a5b04de2"
                  "7f8465d4042f7cdf463dbfa6f149dafca92b60f56b5e2136861cf8d766f1a56b")
ARCHIVE_BYTES = 132_499_092


def parse_sha512(text: str) -> str:
    """Accept Apache's complete hash or whitespace-separated 8/16-hex groups."""
    matches = re.findall(r"\b[0-9a-fA-F]{128}\b", text)
    if len(matches) == 1:
        return matches[0].lower()
    if matches:
        raise ValueError("Multiple Kafka SHA512 checksums")
    compact = "".join(re.findall(r"\b(?:[0-9a-fA-F]{16}|[0-9a-fA-F]{8})\b", text))
    if len(compact) != 128:
        raise ValueError("Could not parse the official Kafka SHA512 checksum")
    return compact.lower()


def _listening() -> bool:
    try:
        with socket.create_connection(("127.0.0.1", 9092), timeout=1):
            return True
    except OSError:
        return False


def _healthy() -> bool:
    from kafka.admin import KafkaAdminClient
    client = None
    try:
        client = KafkaAdminClient(bootstrap_servers="127.0.0.1:9092",
            client_id="masar-health", request_timeout_ms=5000, api_version_auto_timeout_ms=3000)
        client.list_topics()
        return True
    except Exception:
        return False
    finally:
        if client is not None:
            client.close()


def _file_sha512(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha512").hexdigest()


def _expected_distribution(home: Path) -> bool:
    return ((home / "bin/kafka-server-start.sh").is_file()
            and (home / "bin/kafka-storage.sh").is_file()
            and (home / f"libs/kafka_2.13-{VERSION}.jar").is_file())


def _download_distribution(cache: Path) -> Path:
    override = os.environ.get("MASAR_KAFKA_HOME")
    if override:
        home = Path(override).resolve()
        if not _expected_distribution(home):
            raise ValueError(f"MASAR_KAFKA_HOME must contain the pinned Kafka {VERSION} distribution")
        return home
    home = cache / DISTRIBUTION
    if home.exists():
        pins = {".masar-sha512": ARCHIVE_SHA512, kafka_oci.MARKER: kafka_oci.LAYER_SHA256}
        if _expected_distribution(home) and any(
            (home / marker).is_file() and (home / marker).read_text().strip() == expected
            for marker, expected in pins.items()
        ):
            return home
        raise ValueError("Kafka cache is incomplete or unverified. Restart in a clean runtime.")
    cache.mkdir(parents=True, exist_ok=True)
    archive = cache / f"{DISTRIBUTION}.tgz"
    archive_good = archive.is_file() and _file_sha512(archive) == ARCHIVE_SHA512
    registry_failure = None
    if not archive_good and platform.system() == "Linux" and platform.machine() == "x86_64":
        with tempfile.TemporaryDirectory(prefix="kafka-registry-", dir=cache) as staging:
            try:
                extracted = kafka_oci.unpack_pinned_distribution(Path(staging))
            except (URLError, TimeoutError, ConnectionError) as exc:
                # The official archive is an independent transport, not an unverified mirror.
                registry_failure = str(getattr(exc, "code", type(exc).__name__))
            else:
                if not _expected_distribution(extracted):
                    raise ValueError("Kafka registry layer does not contain the pinned broker")
                (extracted / kafka_oci.MARKER).write_text(kafka_oci.LAYER_SHA256 + "\n")
                extracted.rename(home)
                return home
    if not archive_good:
        with tempfile.NamedTemporaryFile(dir=cache, suffix=".part", delete=False) as handle:
            temporary = Path(handle.name)
        try:
            # --max-time is a wall clock, not just an idle socket timeout.
            proc = subprocess.run(["curl", "--fail", "--silent", "--show-error",
                "--location", "--proto", "=https", "--proto-redir", "=https",
                "--connect-timeout", "12", "--max-time", "100", "--retry", "1",
                "--retry-max-time", "110", "--max-filesize", str(ARCHIVE_BYTES),
                "--output", str(temporary), ARCHIVE_URL],
                capture_output=True, text=True, timeout=220)
            if proc.returncode != 0:
                registry_note = f"Registry unavailable ({registry_failure}); " if registry_failure else ""
                raise RuntimeError(registry_note + f"Kafka download failed ({temporary.stat().st_size} bytes): "
                                   + proc.stderr[-1000:].strip())
            if temporary.stat().st_size != ARCHIVE_BYTES or _file_sha512(temporary) != ARCHIVE_SHA512:
                raise ValueError("Kafka download size or SHA-512 mismatch")
            temporary.replace(archive)
        finally:
            temporary.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory(prefix="kafka-unpack-", dir=cache) as staging:
        with tarfile.open(archive, "r:gz") as bundle:
            for member in bundle.getmembers():
                path = Path(member.name)
                if (path.is_absolute() or ".." in path.parts or not path.parts or path.parts[0] != DISTRIBUTION
                        or not (member.isfile() or member.isdir())):
                    raise ValueError("Unexpected entry in Kafka distribution")
            bundle.extractall(staging, filter="data")
        extracted = Path(staging) / DISTRIBUTION
        if not _expected_distribution(extracted):
            raise ValueError("Kafka archive does not contain the pinned distribution")
        (extracted / ".masar-sha512").write_text(ARCHIVE_SHA512 + "\n")
        extracted.rename(home)
    return home


def prepare_kafka(cache: Path) -> Path:
    """Fetch and validate Kafka once before the native notebook runs."""
    return _download_distribution(Path(cache).resolve())


def start_kafka(root: Path) -> dict:
    """Start the local broker and retain useful bounded diagnostics on failure."""
    root = Path(root).resolve()
    runtime = root / "outputs/_kafka_runtime"
    runtime.mkdir(parents=True, exist_ok=True)
    phase = "existing_endpoint"
    started = time.monotonic()
    times = {}
    tick = started
    def advance(next_phase):
        nonlocal phase, tick
        now = time.monotonic()
        times[phase] = round(now - tick, 3)
        phase, tick = next_phase, now
    try:
        result = _start_kafka(root, runtime, advance)
    except Exception as exc:
        advance("failed")
        detail = exc.stderr if isinstance(exc, subprocess.CalledProcessError) else str(exc)
        write_json(runtime / "startup_diagnostic.json", {"status": "FAILED", "failed_phase": list(times)[-1],
            "elapsed_s": round(time.monotonic() - started, 3), "phase_seconds": times,
            "error_type": type(exc).__name__, "detail": (detail or "")[-1500:]})
        raise RuntimeError(f"Kafka failed at {list(times)[-1]}: {(detail or str(exc))[-1000:]}") from exc
    advance("complete")
    write_json(runtime / "startup_diagnostic.json", {"status": result["status"],
        "elapsed_s": round(time.monotonic() - started, 3), "phase_seconds": times})
    return result


def _start_kafka(root: Path, runtime: Path, advance) -> dict:
    state = runtime / "process.json"
    if _listening():
        if not _healthy():
            raise RuntimeError("Port 9092 is occupied but Kafka is not healthy. Inspect the service before continuing.")
        return {"status": "REUSED_HEALTHY_LOCAL_BROKER", "bootstrap_servers": "127.0.0.1:9092",
                "owned": False, "broker_version_target": VERSION}
    advance("distribution")
    home = prepare_kafka(runtime / "distribution")
    advance("storage")
    config = runtime / "server.properties"
    log_dir = runtime / "broker-data"
    config.write_text("\n".join([
        "process.roles=broker,controller", "node.id=1",
        "controller.quorum.voters=1@127.0.0.1:9093", "controller.listener.names=CONTROLLER",
        "listeners=PLAINTEXT://127.0.0.1:9092,CONTROLLER://127.0.0.1:9093",
        "advertised.listeners=PLAINTEXT://127.0.0.1:9092",
        "listener.security.protocol.map=CONTROLLER:PLAINTEXT,PLAINTEXT:PLAINTEXT",
        "inter.broker.listener.name=PLAINTEXT", "num.partitions=2",
        "offsets.topic.replication.factor=1", "transaction.state.log.replication.factor=1",
        "transaction.state.log.min.isr=1", "group.initial.rebalance.delay.ms=0",
        "auto.create.topics.enable=false", "num.network.threads=2", "num.io.threads=2",
        "log.retention.hours=24", f"log.dirs={log_dir}", "" ]), encoding="utf-8")
    environment = os.environ.copy()
    environment["KAFKA_HEAP_OPTS"] = "-Xms128m -Xmx384m"
    environment["LOG_DIR"] = str(runtime / "logs")
    if not (log_dir / "meta.properties").is_file():
        cluster = subprocess.check_output([str(home / "bin/kafka-storage.sh"), "random-uuid"],
                                          env=environment, text=True, timeout=30).strip()
        subprocess.run([str(home / "bin/kafka-storage.sh"), "format", "-t", cluster, "-c", str(config)],
                       env=environment, check=True, capture_output=True, text=True, timeout=60)
    advance("launch")
    log_path = runtime / "broker.log"
    with log_path.open("a", encoding="utf-8") as log:
        process = subprocess.Popen([str(home / "bin/kafka-server-start.sh"), str(config)],
            env=environment, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    value = {"pid": process.pid, "config": str(config), "log": str(log_path),
             "bootstrap_servers": "127.0.0.1:9092", "broker_version_target": VERSION, "owned": True}
    state.write_text(json.dumps(value, indent=2) + "\n")
    advance("broker_readiness")
    deadline = time.monotonic() + 90
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError("Kafka stopped during startup. Read " + str(log_path))
        if _listening() and _healthy():
            return {**value, "status": "STARTED_HEALTHY_LOCAL_BROKER"}
        time.sleep(1)
    stop_kafka(root)
    raise TimeoutError("Kafka did not become healthy. Read " + str(log_path))


def stop_kafka(root: Path) -> dict:
    """Stop only a process whose saved PID still names this exact config."""
    state = Path(root).resolve() / "outputs/_kafka_runtime/process.json"
    if not state.is_file():
        return {"status": "NO_OWNED_BROKER"}
    value = json.loads(state.read_text())
    pid = value["pid"]
    try:
        command = (Path("/proc") / str(pid) / "cmdline").read_bytes().replace(b"\0", b" ").decode()
    except (FileNotFoundError, ProcessLookupError):
        return {"status": "ALREADY_STOPPED"}
    if value["config"] not in command or "kafka" not in command.lower():
        raise RuntimeError("Saved PID no longer identifies this Kafka process; no process was stopped")
    os.killpg(pid, signal.SIGTERM)
    return {"status": "STOP_REQUESTED", "pid": pid}
