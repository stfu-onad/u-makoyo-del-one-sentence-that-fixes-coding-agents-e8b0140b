#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line targets the broken verification loop: agents declaring work done
without running the tests or admitting what went untested.
"""
import os

ENTRY = (
    "Never call a task done until you run the project's tests "
    "and quote the exact output; list anything untested as untested, "
    "never as working."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
