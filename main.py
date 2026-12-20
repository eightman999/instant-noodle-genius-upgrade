import os
from pathlib import Path

TEXT = (
    "Add one jammy soft egg and a spoon of chili crisp: "
    "the runny yolk turns thin packet broth into glossy "
    "restaurant gold in four minutes."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
