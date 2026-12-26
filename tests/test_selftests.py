"""Run the built-in self-test of every skill script that has a --selftest or --self-test option."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import pytest

SKILLS = Path(__file__).resolve().parent.parent / "skills"
# asd-ste100's ste_tool.py is not matched on purpose: its self-test needs the user's own copy of the specification.
SCRIPTS = {p.relative_to(SKILLS).as_posix(): m.group(1) for p in sorted(SKILLS.glob("*/scripts/*.py"))
           if (m := re.search(r'"(--self-?test)"', p.read_text(encoding="utf-8")))}


def test_selftests_are_discovered():
    assert {"math-audit/scripts/check_math_audit.py", "paper-format-converter/scripts/safe_extract.py"} <= set(SCRIPTS)


@pytest.mark.parametrize("script", SCRIPTS)
def test_selftest_passes(script):
    r = subprocess.run([sys.executable, "-I", "-B", str(SKILLS / script), SCRIPTS[script]],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
    if r.returncode == 2 and "BLOCKED: no LaTeX compiler" in r.stdout:
        pytest.skip("needs a LaTeX compiler")
    assert r.returncode == 0, r.stdout + r.stderr
