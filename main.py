"""Write the 3 A.M. refactor commit message to /output/entry.txt."""

import os

LINE = (
    "refactor!: at 3:00 a.m. I replaced Postgres with a global dict named "
    "trustMe; queries fly now, persistence was mostly a vibe anyway"
)


def main() -> None:
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise SystemExit("line violates the 1-160 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Binary write: exact UTF-8 bytes, no trailing newline, no translation.
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
