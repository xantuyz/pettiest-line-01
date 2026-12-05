"""Write the make.fun entry for "The Pettiest Line a Program Ever Delivered".

The entry is a single fixed line: a to-do app so passive-aggressive that it
files "Delete this app" under "Someday" instead of doing anything about it.
No refusal, no action -- just rescheduling the threat forever.

Running ``python3 main.py [OUTPUT_DIR]`` writes ``entry.txt`` containing
exactly that line plus a trailing newline, as UTF-8, with mode 0644.
The output directory is taken from the first command-line argument when
given, otherwise from the ``MAKEFUN_OUTPUT_DIR`` environment variable,
otherwise ``/output``.

Only the Python standard library is used. The script is deterministic:
no randomness, no clock, no network, and no file reads.
"""

import os
import sys

ENTRY = 'My to-do app files "Delete this app" under "Someday".'

# Gate limits from the bounty rules: one line, 1-140 characters, ASCII only.
MAX_LEN = 140


def resolve_output_dir(argv):
    """Return the output directory: argv[1], then MAKEFUN_OUTPUT_DIR, then /output."""
    if len(argv) > 1 and argv[1]:
        return argv[1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def main(argv):
    if not ENTRY:
        raise ValueError("ENTRY must not be empty")
    if len(ENTRY) > MAX_LEN:
        raise ValueError("ENTRY must be at most %d characters" % MAX_LEN)
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    if not ENTRY.isascii():
        raise ValueError("ENTRY must be ASCII only")
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (ENTRY + "\n").encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        view = memoryview(data)
        while view:
            written = os.write(fd, view)
            view = view[written:]
    finally:
        os.close(fd)


if __name__ == "__main__":
    main(sys.argv)
