"""One Line, One Whole Story - variant D: "The Bread".

Writes a single one-line story (1-240 characters) to /output/entry.txt.
The story: a year of perfect grief, kept alive by following a dead
mother's recipe exactly, broken by one deliberate mistake - and laughter.
"""

import os

STORY = (
    "Ana baked her late mother's bread every morning for a year, following "
    "the recipe exactly; this morning she burned it on purpose, and for "
    "the first time since the funeral, she laughed."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = STORY.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("story must be a single line")
    if not 1 <= len(text) <= 240:
        raise ValueError(f"story must be 1-240 chars, got {len(text)}")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
