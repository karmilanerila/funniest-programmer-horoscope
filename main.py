#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope entry.

Writes one horoscope line (a single line, at most 159 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Nothing else is built or run; the line
is the whole work.
"""

import os

LINE = (
    "Leo, the stars say your Friday deploy will go smoothly, "
    "which is exactly why you should not ship it."
)


def write_entry(path: str) -> None:
    """Write the horoscope line as plain UTF-8 bytes, no trailing newline.

    Written directly with open("wb") + chmod 0644: the grader runs as
    user 65534, so no tempfile/mkstemp (0600) and no removal of /output.
    """
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)


def main() -> None:
    # The gate allows 1-159 UTF-8 characters, not only whitespace.
    # Fail loudly here rather than shipping an entry the gate refuses.
    if not 1 <= len(LINE) <= 159 or not LINE.strip():
        raise SystemExit("horoscope line violates the 1-159 character gate")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("horoscope line must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
