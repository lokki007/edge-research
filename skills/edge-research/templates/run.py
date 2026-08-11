"""
run.py — runs/<name>/run.py

Env-cleared launcher for harness.py. On Windows under the hermes-agent
parent process, PYTHONPATH/VIRTUAL_ENV/PYTHONHOME leak into the child,
which makes `python` resolve to a broken uv-managed 3.11 stdlib and
crash with `AssertionError: SRE module mismatch` on `import re`.

This wrapper hard-clears the leak and re-execs into the system Python
(3.14 by default) so harness.py runs deterministically.

Usage (identical to harness.py):
    python run.py --candidate <path> --experiment <name> --description <text> \\
                  [--primary-score N] [--worst-case-delta N] [--status ...]
"""
import os, sys, subprocess

# Clear every leaked var that can hijack the Python interpreter.
for var in ("PYTHONPATH", "VIRTUAL_ENV", "PYTHONHOME"):
    os.environ.pop(var, None)
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["PYTHONIOENCODING"] = "utf-8"
os.environ["PYTHONUTF8"] = "1"

# Resolve cwd so harness.py's pathlib lookups for evals/ find relative files.
here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)

# System Python 3.14. Override here if your environment differs.
PY = r"C:\Python314\python.exe"
if not os.path.exists(PY):
    PY = sys.executable  # fallback

cmd = [PY, "harness.py"] + sys.argv[1:]
result = subprocess.run(cmd, env=os.environ)
sys.exit(result.returncode)