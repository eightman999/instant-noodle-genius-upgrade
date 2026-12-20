import os
from pathlib import Path

TEXT = (
    "Stir in a jammy soft egg and a spoon of chili crisp: "
    "the yolk melts into the broth and turns packet noodles "
    "into glossy, slurp-worthy gold."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
