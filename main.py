#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to the output file."""

import os
import stat

SENTENCE = (
    "We were coming, honest — the door clicked shut while we hung "
    "on the hallway hook arguing over whose turn it was to jingle "
    "against the loose change in your coat pocket."
)


def output_path():
    """Return the entry path, honouring an OUTPUT_DIR override."""
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
