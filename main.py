"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """My commute is eleven seconds long and I was still late, which tells you everything about my relationship with opening my laptop."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
