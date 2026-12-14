import os
from pathlib import Path

EXCUSE_PARTS = (
    "Sorry it's late",
    " — ",
    "I asked an AI to save me 40 minutes, spent 3 hours correcting its 14 confident drafts, then did the job myself at midnight. ",
    "The robot has been fired; sending by 9.",
)
EXCUSE = "".join(EXCUSE_PARTS)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
