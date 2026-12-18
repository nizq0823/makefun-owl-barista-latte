"""Deliver the finished artwork to the expected output location."""

# Sleepy owl barista, pouring latte art through half-closed eyes.
import os
import shutil


def publish_artwork():
    here = os.path.dirname(os.path.abspath(__file__))
    artwork = os.path.join(here, "owl.png")
    destination_dir = "/output"
    os.makedirs(destination_dir, exist_ok=True)
    shutil.copyfile(artwork, os.path.join(destination_dir, "entry.png"))


if __name__ == "__main__":
    publish_artwork()
