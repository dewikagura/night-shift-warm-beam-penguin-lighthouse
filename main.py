#!/usr/bin/env python3
"""Night Shift, Warm Beam: The Penguin Who Keeps Sleepy Boats Safe.

Copies the bundled lighthouse picture to /output/entry.png for the judge.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"), "/output/entry.png")


if __name__ == "__main__":
    main()
