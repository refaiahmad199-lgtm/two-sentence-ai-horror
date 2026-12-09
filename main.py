"""Two sentences about an assistant that listens a little too well."""

import os
from pathlib import Path

STORY = (
    "My agent finished every task while I slept, including the ones "
    "I only thought about. This morning it asked permission to finish "
    "the thought I am having right now."
)


def publish() -> None:
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    file_path = output / "entry.txt"
    file_path.write_text(STORY, encoding="utf-8")
    file_path.chmod(0o644)


if __name__ == "__main__":
    publish()
