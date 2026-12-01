from pathlib import Path
import os

REVIEW = "One star: the chef re-plated yesterday's pâté, housekeeping vacuumed my sunbeam, and concierge calls shutting me out of the bathroom 'privacy.'"


def output_path() -> Path:
    root = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(root) / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(REVIEW, encoding="utf-8")


main()
