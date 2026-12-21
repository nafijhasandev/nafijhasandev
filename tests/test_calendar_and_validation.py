from PIL import Image
import pytest
from neon.calendar import month_labels
from verify_game import verify
from PIL import ImageDraw
from neon.sprites import starfield
from neon.theme import context


def test_month_labels_handle_new_year_and_keep_column_alignment():
    data = {"weeks": [
        {"days": [{"date": day}]}
        for day in ("2025-12-07", "2025-12-14", "2025-12-21", "2025-12-28", "2026-01-04")
    ]}
    assert month_labels(data) == ((0, "Dec"), (4, "Jan"))


def test_month_labels_handle_empty_weeks():
    assert month_labels({"weeks": []}) == ()
    assert month_labels({"weeks": [{"days": []}, {"days": [{"date": "2026-02-01"}]}]}) == ((1, "Feb"),)


def test_one_pixel_star_handles_fractional_coordinates():
    class Field:
        stars = [{"x": -.014550390277959125, "y": 1.985925065194396,
                  "brightness": .63, "size": 1}]

    draw = ImageDraw.Draw(Image.new("RGBA", (100, 100)))
    starfield(draw, Field(), context())


def test_validator_accepts_complete_game(tmp_path):
    path = tmp_path / "game.gif"
    first = Image.new("RGB", (960, 396), "cyan")
    second = Image.new("RGB", (960, 396), "pink")
    first.save(path, save_all=True, append_images=[second], loop=0, duration=80)
    verify(path)


@pytest.mark.parametrize("size,loop", [((10, 10), 0), ((960, 396), 1)])
def test_validator_rejects_wrong_dimensions_or_looping(tmp_path, size, loop):
    path = tmp_path / "bad.gif"
    Image.new("RGB", size).save(path, loop=loop, duration=80)
    with pytest.raises(ValueError):
        verify(path)
