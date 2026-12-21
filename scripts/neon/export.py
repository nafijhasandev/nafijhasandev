"""Encode paletted frames to keep long animations within runner memory limits."""

from pathlib import Path
from PIL import Image


def save_gif(frames, output, frame_duration, preview=None):
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    encoded = []
    for frame in frames:
        if not encoded and preview:
            Path(preview).parent.mkdir(parents=True, exist_ok=True)
            frame.save(preview)
        encoded.append(frame.quantize(colors=128, method=Image.Quantize.FASTOCTREE,
                                      dither=Image.Dither.NONE))
    if not encoded:
        raise ValueError("The game did not produce any animation frames")
    durations = [frame_duration] * len(encoded)
    durations[0] = 1000
    durations[-1] = 1600
    encoded[0].save(output, format="GIF", save_all=True, append_images=encoded[1:],
                    duration=durations, loop=0, optimize=True)
    return len(encoded)
