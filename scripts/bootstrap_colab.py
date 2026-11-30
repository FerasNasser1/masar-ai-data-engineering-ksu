"""Load the academy's pinned Day 1 code and fixed dataset into the runtime."""
from pathlib import Path
import runpy
import shutil
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = "https://github.com/almiyead-rgb/masar-ai-data-engineering-ksu.git"
REVISION = "e5d3d6977e9ae159b2df23e6d41625fd1029131f"
SUPPORT = [
    "requirements-course.txt", "runtime-target.json", "data/masar-small-v1",
    "templates/LAB_NOTES.md", "templates/BENCHMARKS.md",
    "templates/DECISIONS.md", "templates/PROJECT_README.md",
    "src/masar/benchmark.py", "src/masar/bronze.py", "src/masar/colab.py",
    "src/masar/cost.py", "src/masar/native_contracts.py", "src/masar/runtime.py",
    "src/masar/sources.py", "src/masar/workspace.py",
]


def prepare(install=False):
    bootstrap = ROOT / "scripts/_academy_day01.py"
    if not bootstrap.is_file() or any(not (ROOT / item).exists() for item in SUPPORT):
        with TemporaryDirectory() as tmp:
            subprocess.run(["git", "init", "-q", tmp], check=True)
            subprocess.run(["git", "-C", tmp, "fetch", "--quiet", "--depth=1", UPSTREAM, REVISION], check=True)
            subprocess.run(["git", "-C", tmp, "checkout", "FETCH_HEAD", "--",
                            "scripts/bootstrap_colab.py", *SUPPORT], check=True)
            for item in SUPPORT:
                source, dest = Path(tmp) / item, ROOT / item
                dest.parent.mkdir(parents=True, exist_ok=True)
                if source.is_dir():
                    shutil.copytree(source, dest, dirs_exist_ok=True)
                else:
                    shutil.copy2(source, dest)
            shutil.copy2(Path(tmp) / "scripts/bootstrap_colab.py", bootstrap)
    return runpy.run_path(str(bootstrap))["prepare"](install=install)
