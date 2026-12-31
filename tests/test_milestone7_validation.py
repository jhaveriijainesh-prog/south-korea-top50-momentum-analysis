import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_milestone7_validation_script():
    completed = subprocess.run(
        [sys.executable, "scripts/validate_milestone7.py"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert completed.returncode == 0, completed.stderr
    assert "Cleaning invariants" in completed.stdout
    assert "Analytical export invariants" in completed.stdout
