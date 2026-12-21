import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))


@pytest.fixture
def contributions():
    return {
        "username": "nafijhasandev",
        "total_contributions": 20,
        "weeks": [{"days": [
            {"date": "2026-01-01", "count": level, "level": level}
            for level in levels
        ]} for levels in ((1, 0, 2, 0, 3, 0, 4), (0, 4, 0, 3, 0, 2, 1))],
    }
