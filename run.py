"""
run.py — env-cleared runner for the autoresearch harness (v1).

Wraps harness.py so we can drop the leaked PYTHONPATH/VIRTUAL_ENV that
make Python 3.14 fall through to a broken uv-managed 3.11 stdlib.

Usage:
    python run.py --candidate ... --experiment ... --description ...
"""
import os, sys, subprocess

for var in ("PYTHONPATH", "VIRTUAL_ENV", "PYTHONHOME"):
    os.environ.pop(var, None)
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["PYTHONIOENCODING"] = "utf-8"
os.environ["PYTHONUTF8"] = "1"

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)

PY = r"C:\Python314\python.exe"
cmd = [PY, "harness.py"] + sys.argv[1:]
result = subprocess.run(cmd, env=os.environ)
sys.exit(result.returncode)