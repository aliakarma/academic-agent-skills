"""Run the built-in self-tests of the checkers that ship with math-audit and math-lean."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

SKILLS = Path(__file__).resolve().parent.parent / "skills"


@pytest.mark.parametrize("script", ["math-audit/scripts/check_math_audit.py", "math-lean/scripts/check_lean.py"])
def test_selftest_passes(script):
    r = subprocess.run([sys.executable, "-I", str(SKILLS / script), "--selftest"], capture_output=True, text=True)
    assert r.returncode == 0 and "selftest ok" in r.stdout, r.stdout + r.stderr
