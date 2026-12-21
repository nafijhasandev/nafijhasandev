"""Check that a complete readable animation exists before publishing it."""

import argparse
from pathlib import Path
from PIL import Image


def verify(path):
    path = Path(path)
    with Image.open(path) as animation:
        if animation.format != "GIF" or animation.info.get("loop") != 0:
            raise ValueError("Expected an infinitely looping GIF")
        if animation.size != (960, 396):
            raise ValueError(f"Unexpected game dimensions: {animation.size}")
        for index in range(animation.n_frames):
            animation.seek(index)
            animation.load()
            if animation.info.get("duration", 0) <= 0:
                raise ValueError(f"Frame {index} has no display duration")
        print(f"Verified {animation.n_frames} frames; {path.stat().st_size:,} bytes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path")
    verify(parser.parse_args().path)
