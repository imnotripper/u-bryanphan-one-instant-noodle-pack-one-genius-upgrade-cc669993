#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes the winning one-sentence upgrade to /output/entry.txt, exactly
as the competition requires: one sentence, UTF-8, 1-180 characters.
"""

import os

ENTRY = "Fry the seasoning oil with garlic and chilli flakes before adding water — the whole bowl smells like a night-market stall and tastes twice as expensive."


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Verify what was actually written: read it back and require the
    # exact bytes (single line, exact character count, UTF-8).
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "written entry does not match ENTRY"
    print(ENTRY)


if __name__ == "__main__":
    main()
