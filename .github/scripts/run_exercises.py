"""Run every script in the *-ampliacion exercise folders.

Scripts that end with asserts must print "Todas las comprobaciones correctas".
Interactive scripts (they call input()) have no asserts: each one reads a
canned answer file from .github/ci/stdin/<script>.txt and must exit with code 0.
Run it from the repository root: python .github/scripts/run_exercises.py
"""

import os
import subprocess
import sys
from pathlib import Path

SUCCESS_LINE = "Todas las comprobaciones correctas"
STDIN_DIR = Path(".github/ci/stdin")
TIMEOUT_SECONDS = 60


def run(script, stdin_text):
    """Run one script from its own folder and return (exit code, output)."""
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    try:
        result = subprocess.run(
            [sys.executable, "-B", script.name],
            cwd=script.parent,
            input=stdin_text,
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired:
        return None, f"timed out after {TIMEOUT_SECONDS} s"
    return result.returncode, result.stdout + result.stderr


def main():
    scripts = sorted(Path(".").glob("ut*/*ampliacion*/*.py"))
    fixtures = {path.stem: path for path in STDIN_DIR.glob("*.txt")}
    failures = []  # Scripts that failed
    orphans = []   # Fixtures that match no script

    for script in scripts:
        interactive = "input(" in script.read_text(encoding="utf-8")
        if interactive and script.stem not in fixtures:
            failures.append(script)
            print(f"FAIL {script}: interactive script without {STDIN_DIR}/{script.stem}.txt")
            continue

        if interactive:
            stdin_text = fixtures.pop(script.stem).read_text(encoding="utf-8")
            code, output = run(script, stdin_text)
            passed = code == 0
        else:
            code, output = run(script, "")
            passed = code == 0 and SUCCESS_LINE in output.splitlines()

        print(f"{'ok  ' if passed else 'FAIL'} {script}")
        if not passed:
            failures.append(script)
            print(output)

    # A fixture left over means a script was renamed or removed.
    for name in fixtures:
        orphans.append(name)
        print(f"FAIL {STDIN_DIR}/{name}.txt matches no script")

    # Count only scripts here, so a leftover fixture cannot lower the passed total.
    print(f"{len(scripts) - len(failures)} of {len(scripts)} scripts passed")
    return 1 if failures or orphans else 0


if __name__ == "__main__":
    sys.exit(main())
