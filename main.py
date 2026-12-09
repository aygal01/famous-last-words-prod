"""Famous Last Words Before Prod Breaks.

Writes ONE line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
the thing an AI coding agent says in the instant before it breaks
production. One line, at most 140 characters, plain English.

Deterministic: no randomness, no wall-clock, no network, no model calls.
Python 3.13 standard library only.
"""

import os

LINE = (
    "Deploying now - first I'll drop the users table so the migration "
    "starts from a clean slate. It'll take two seconds, tops."
)


def main():
    # One line, no leading/trailing whitespace, within the 140-char cap.
    assert LINE == LINE.strip(), "entry must not start or end with space"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
