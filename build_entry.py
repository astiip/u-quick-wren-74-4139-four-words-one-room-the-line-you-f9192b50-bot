"""Build helper for the Four Words, One Room entry.

Runs main.py the way the grader runs it, then checks /output/entry.txt
against the gate: UTF-8 text, 1 to 140 characters, not only whitespace,
exactly one line.
"""

import subprocess
import sys

ENTRY_PATH = "/output/entry.txt"


def main() -> int:
    proc = subprocess.run(
        [sys.executable, "-P", "-s", "main.py"],
        capture_output=True,
        text=True,
    )
    print(proc.stdout, end="")
    if proc.returncode != 0:
        print(proc.stderr, end="", file=sys.stderr)
        print("main.py exited %d" % proc.returncode)
        return 1
    raw = open(ENTRY_PATH, "rb").read()
    text = raw.decode("utf-8")
    chars = len(text)
    print("entry.txt: %d chars, %d bytes" % (chars, len(raw)))
    problems = []
    if not 1 <= chars <= 140:
        problems.append("length %d outside 1-140" % chars)
    if not text.strip():
        problems.append("entry is only whitespace")
    if "\n" in text.strip():
        problems.append("entry spans more than one line")
    if problems:
        print("GATE FAIL: " + "; ".join(problems))
        return 1
    print("GATE OK")
    print(repr(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
