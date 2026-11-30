"""Extract the upstream Kafka distribution from a pinned Apache image layer.

The container is not run. Only /opt/kafka files from the verified layer are
unpacked, and the broker still runs on the course's local Java runtime.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tarfile
import time
import urllib.error
import urllib.parse
import urllib.request

# apache/kafka:4.0.2, Linux amd64 manifest sha256:29a81359d19e2fc90b38bba622244e7f85eb4c06affd975de5d1576393ef8a9d
# The selected layer's build verifies the upstream Kafka archive signature.
LAYER_SHA256 = "24043d2011a4e356dbb3f1819f6946748aa4ca8e0d6f9587fb6e723030c026c7"
LAYER_BYTES = 137_997_664
TOKEN_URL = "https://auth.docker.io/token?service=registry.docker.io&scope=repository:apache/kafka:pull"
BLOB_URL = "https://registry-1.docker.io/v2/apache/kafka/blobs/sha256:" + LAYER_SHA256
MARKER = ".masar-oci-sha256"


class _HTTPSRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if urllib.parse.urlsplit(newurl).scheme != "https":
            raise urllib.error.URLError("Non-HTTPS redirect from the Kafka registry")
        # urllib's redirect handler does not forward unredirected headers.
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _download_layer(path: Path) -> None:
    opener = urllib.request.build_opener(_HTTPSRedirect)
    with opener.open(TOKEN_URL, timeout=12) as response:
        token = json.loads(response.read(32_768)).get("token")
    if not isinstance(token, str) or not token:
        raise urllib.error.URLError("Docker Registry did not provide a read-only token")
    request = urllib.request.Request(BLOB_URL, headers={"Accept": "application/octet-stream"})
    request.add_unredirected_header("Authorization", "Bearer " + token)
    digest = hashlib.sha256()
    count = 0
    deadline = time.monotonic() + 110
    with opener.open(request, timeout=20) as response, path.open("wb") as output:
        while chunk := response.read(1024 * 1024):
            count += len(chunk)
            if time.monotonic() > deadline:
                raise TimeoutError("Kafka registry layer transfer exceeded its safety deadline")
            if count > LAYER_BYTES:
                raise ValueError("Kafka registry layer is larger than the pinned size")
            digest.update(chunk)
            output.write(chunk)
    if count != LAYER_BYTES or digest.hexdigest() != LAYER_SHA256:
        raise ValueError("Kafka registry layer size or SHA-256 mismatch")


def unpack_pinned_distribution(staging: Path) -> Path:
    """Stage a verified, native Kafka directory; caller controls atomic caching."""
    path = staging / "kafka-layer.tar.gz"
    _download_layer(path)
    with tarfile.open(path, "r:gz") as archive:
        members = []
        for member in archive.getmembers():
            target = Path(member.name)
            if target.parts[:2] != ("opt", "kafka"):
                continue
            if ".." in target.parts or not (member.isdir() or member.isfile()):
                raise ValueError("Unexpected entry in the verified Kafka image layer")
            members.append(member)
        if not members:
            raise ValueError("Kafka image layer is missing the upstream distribution")
        archive.extractall(staging, members=members, filter="data")
    return staging / "opt/kafka"
