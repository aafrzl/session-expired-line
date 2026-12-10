"""Your Session Has Expired: writes one painful, funny expired-session notice to /output/entry.txt."""

import os
import sys

LINE = "Logged out after 15 minutes of inactivity. Please log in again and retype the 15 minutes of activity we didn't notice."

LIMIT = 199


def write_entry(out_dir: str) -> str:
    if not LINE.strip() or len(LINE) > LIMIT or "\n" in LINE:
        raise ValueError(f"line must be one line of 1 to {LIMIT} characters, got {len(LINE)}")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    write_entry(sys.argv[1] if len(sys.argv) > 1 else "/output")
