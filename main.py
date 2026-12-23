#!/usr/bin/env python3
"""Print and save the name of Santa's backup reindeer."""

import os
import sys

LINE = "Meet Gary, Santa's backup reindeer: on call since 1823, never once called."


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
