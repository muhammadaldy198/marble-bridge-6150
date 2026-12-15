"""Entry for make.fun: One Line: The Funniest Reason You Are Running Late Today."""

import os
import sys

LINE = "I'm late: at 7:42 I pushed the elevator button first, so my toddler made us start over from pajamas."

MIN_CHARS = 1
MAX_CHARS = 200
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line):
    """Raise ValueError unless line passes the bounty gate (1-200 chars, one line)."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}")
    return line


def write_entry(path, line=LINE):
    """Write the validated line as exact UTF-8 bytes with no trailing newline."""
    validate(line)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(line.encode("utf-8"))
    return path


def main():
    path = os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT
    write_entry(path)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
