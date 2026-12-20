"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence about the backup plan for when the Wi-Fi
dies completely, to entry.txt in MAKEFUN_OUTPUT_DIR (fallback ./output/).
"""

import os
from pathlib import Path

ENTRY = (
    "When the Wi-Fi dies, I knock next door with a casserole and trade it "
    "for my neighbor's password, which she now changes every time she "
    "smells lasagna."
)

GATE = 240  # competition gate: entry.txt must be 1..240 characters


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert len(text) <= GATE - 5, f"entry is {len(text)} chars, gate is {GATE}"
    assert len(text.encode("utf-8")) <= GATE - 5, "entry bytes exceed gate margin"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    assert "http" not in text and "@" not in text, "no links or account names"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "./output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
