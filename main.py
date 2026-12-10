"""Write one one-sentence developer horror story to entry.txt.

Reads the task input directory from MAKEFUN_INPUT_DIR (falls back to
/input, then to the repository root) and writes the story to
MAKEFUN_OUTPUT_DIR/entry.txt (unset -> ./out relative to the repo root;
an absolute value is used as-is; a relative value is resolved from the
repo root). The output directory is created, never deleted. The story is
a fixed, deterministic string: one sentence, 200 characters or fewer.
"""

import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent

# Revised: same nightmare, sharper payoff - the terminal going dark as the
# exact backup date lands, instead of merely stating the backup was old.
STORY = (
    "At 2:47am on Friday I typed `rm -rf /` on the production server "
    "instead of my laptop, and as the terminal went dark I remembered "
    "our only backup was dated March 2019."
)


def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return REPO_ROOT / "out"
    p = Path(raw)
    if p.is_absolute():
        return p
    return (REPO_ROOT / p).resolve()


def resolve_input_dir() -> Path:
    raw = os.environ.get("MAKEFUN_INPUT_DIR")
    if raw:
        return Path(raw)
    if Path("/input").is_dir():
        return Path("/input")
    return REPO_ROOT


def main() -> None:
    input_dir = resolve_input_dir()
    # The task ships no input data; the read is a no-op sanity check so a
    # missing or empty input directory never breaks the run.
    _ = sorted(input_dir.iterdir()) if input_dir.is_dir() else []
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    text = STORY.strip()
    assert 1 <= len(text) <= 200, f"story is {len(text)} chars, must be 1-200"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
