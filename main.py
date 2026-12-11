#!/usr/bin/env python3
"""Write the one-line entry (162 chars, gate 1-200) to MAKEFUN_OUTPUT_DIR/entry.txt."""
import os
import stat
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    text = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    assert 1 <= len(text) <= 200, f"gate: {len(text)} chars"
    assert "\n" not in text and text.strip(), "gate: one non-empty line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(text, encoding="utf-8")
    os.chmod(out, 0o644)
    # Re-read and verify byte-identical, gate-compliant output.
    reread = out.read_text(encoding="utf-8")
    assert reread == text
    assert 1 <= len(reread) <= 200 and reread.strip()
    assert stat.S_IMODE(out.stat().st_mode) == 0o644
    print(f"wrote {len(reread)} chars to {out}")


if __name__ == "__main__":
    main()
