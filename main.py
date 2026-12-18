"""World's Worst Alarm Clock: Wake the Cat.

Writes the finished 1024x1024 caption-free image to /output/entry.png.
The gag: a tiny frantic alarm clock plays tug-of-war with a rope tied
around a huge orange cat's ear, stretching it comically long, while the
cat sleeps on blissfully, completely unmoved.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def main():
    # Deterministic: the shipped image is copied byte for byte, every run.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)


if __name__ == "__main__":
    main()
