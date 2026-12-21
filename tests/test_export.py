from PIL import Image
import pytest
from neon.export import save_gif


def test_output_is_animated_looping_and_has_preview(tmp_path):
    output = tmp_path / "game.gif"
    preview = tmp_path / "preview.png"
    frames = (Image.new("RGB", (24, 24), color) for color in ("cyan", "purple", "gold"))
    assert save_gif(frames, output, 80, preview) == 3
    with Image.open(output) as gif:
        assert gif.n_frames == 3
        assert gif.info["loop"] == 0
        assert gif.info["duration"] == 1000
        gif.seek(2)
        assert gif.info["duration"] == 1600
    with Image.open(preview) as image:
        assert image.getpixel((0, 0)) == (0, 255, 255)


def test_empty_export_fails_clearly(tmp_path):
    with pytest.raises(ValueError, match="did not produce"):
        save_gif(iter(()), tmp_path / "game.gif", 80)
