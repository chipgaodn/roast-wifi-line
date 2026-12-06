"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single roast line aimed at the Wi-Fi that betrays its owner
at the worst possible moment: full bars, then a perfectly timed death
the instant the boss unmutes, followed by the router blinking its
little light as if it were the one having a hard day.

Python 3 standard library only. Deterministic: the same bytes on
every run.
"""

LINE = (
    "My Wi-Fi waits until my boss unmutes me to die, then blinks "
    "its little light like it's the one having a hard day."
)


import hashlib
import os
import sys


def resolve_output_path():
    """Output dir from MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    if not 1 <= len(LINE) <= 180:
        print(f"error: line is {len(LINE)} characters, must be 1-180",
              file=sys.stderr)
        sys.exit(1)
    if LINE != LINE.strip() or "\n" in LINE:
        print("error: line must be a single non-blank line",
              file=sys.stderr)
        sys.exit(1)

    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Confirmation: read the file back and verify it holds exactly the
    # line we meant to write, then report its sha256 so any later run
    # can be checked byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != (LINE + "\n").encode("utf-8"):
        print("error: entry.txt does not match the intended line",
              file=sys.stderr)
        sys.exit(1)
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {len(LINE)} characters to {path}")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()

