"""One Line, 2027 entry: write the call to entry.txt."""

import os
from pathlib import Path

ENTRY = "In March 2027 the US Treasury will quietly auction 18,000 seized Bitcoin to buy gold — trading the future for the vault and calling the retreat strategy."


def main() -> None:
    text = ENTRY.strip()
    if not text or not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 non-blank characters")
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(text.encode("utf-8"))
    print(f"wrote entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
