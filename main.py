#!/usr/bin/env python3
"""Write the winning Madam Moiselle DIY recipe to /output/entry.txt.

Gate (kit/RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 280
characters, not only whitespace.
"""

import os

ENTRY = (
    "Madam Moiselle DIY: 30% top orange, mandarin, bergamot, orange blossom; "
    "40% heart Turkish rose, jasmine, ylang ylang, mimosa; "
    "30% base patchouli, white musk, vanilla, vetiver, tonka, opoponax "
    "in perfumer's alcohol. Macerate 4 wks, shake daily, filter. "
    "Patch-test; flammable."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry {len(ENTRY)} chars, outside 1-280 gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Write-verification: read back and assert the file is exactly ENTRY + "\n".
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "written file does not match ENTRY exactly"
    assert len(written) - 1 == len(ENTRY) == 274, "char count drifted"
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars, verified)")


if __name__ == "__main__":
    main()
