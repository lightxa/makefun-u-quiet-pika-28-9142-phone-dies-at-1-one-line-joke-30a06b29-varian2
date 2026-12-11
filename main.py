import os
from pathlib import Path

LINE = (
    "My phone hit 1% and I started bargaining with it like a hostage "
    "negotiator: 'Just give me the directions, then you can die in peace.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
