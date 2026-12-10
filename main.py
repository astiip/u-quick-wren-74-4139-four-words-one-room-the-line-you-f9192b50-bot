"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (at most 140 characters) to /output/entry.txt: a sentence
of direct speech said out loud in a room and immediately regretted, with
one sentence of context before it.
"""

import os

ENTRY = (
    'The interview panel had just asked about my biggest weakness. '
    '"Honestly? I only applied because my mum said the free lunch was good."'
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit("entry is %d chars, outside the 1-140 gate" % len(ENTRY))
    if not ENTRY.strip() or "\n" in ENTRY.strip():
        raise SystemExit("entry must be one non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote /output/entry.txt (%d chars)" % len(ENTRY))


if __name__ == "__main__":
    main()
