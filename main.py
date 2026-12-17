"""Tiny 3 a.m. blame-shield entry: emit one carefully chosen line."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = 200


def main() -> None:
    confession = (HERE / "line.txt").read_text(encoding="utf-8").strip()
    assert confession, "the blame line must not be empty"
    assert "\n" not in confession, "expected exactly one line"
    assert len(confession) <= LIMIT, f"line exceeds {LIMIT} characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(confession + "\n", encoding="utf-8")
    print(confession)


if __name__ == "__main__":
    main()
