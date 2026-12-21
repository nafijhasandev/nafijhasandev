from copy import deepcopy
import random
import pytest

from gh_space_shooter.game.game_state import GameState
from gh_space_shooter.game import animator as engine
from gh_space_shooter.game.strategies.random_strategy import RandomStrategy
from neon.formation import reinforced_calendar


def test_sparse_calendar_is_half_full_without_changing_real_stats(contributions):
    original = deepcopy(contributions)
    random_state = random.getstate()
    battle, added = reinforced_calendar(contributions)
    assert contributions == original
    assert random.getstate() == random_state
    assert battle["total_contributions"] == contributions["total_contributions"]
    assert len(GameState(battle).enemies) == 182
    assert added == 174
    for week_index, week in enumerate(contributions["weeks"]):
        for day_index, day in enumerate(week["days"]):
            new_day = battle["weeks"][week_index]["days"][day_index]
            assert new_day["count"] == day["count"]
            if day["level"]:
                assert new_day == day
    assert reinforced_calendar(contributions) == (battle, added)


def test_empty_calendar_is_balanced_across_all_columns():
    battle, added = reinforced_calendar({"weeks": [], "username": "test", "total_contributions": 0})
    assert added == 182
    assert len(GameState(battle).enemies) == 182
    counts = [sum(day["level"] > 0 for day in week["days"]) for week in battle["weeks"]]
    assert set(counts) == {3, 4}
    assert all(day["count"] == 0 for week in battle["weeks"] for day in week["days"])


def test_dense_real_calendar_keeps_every_original_target():
    data = {"weeks": [{"days": [{"date": "", "count": 1, "level": 1} for _ in range(7)]}
                      for _ in range(52)], "username": "test", "total_contributions": 364}
    battle, added = reinforced_calendar(data)
    assert added == 0
    assert battle == data


@pytest.mark.parametrize("fill", [-0.1, 1.1])
def test_invalid_density_is_rejected(contributions, fill):
    with pytest.raises(ValueError):
        reinforced_calendar(contributions, fill)


def test_reinforced_battle_lasts_longer_and_still_clears_every_enemy(contributions, monkeypatch):
    class StateRecorder:
        def __init__(self, state, context, watermark=False):
            self.state = state

        def render_frame(self):
            return len(self.state.enemies)

    monkeypatch.setattr(engine, "Renderer", StateRecorder)
    random_state = random.getstate()
    try:
        random.seed(730)
        original = list(engine.Animator(contributions, RandomStrategy(), fps=25).generate_frames())
        battle, _ = reinforced_calendar(contributions)
        random.seed(730)
        reinforced = list(engine.Animator(battle, RandomStrategy(), fps=25).generate_frames())
    finally:
        random.setstate(random_state)
    assert reinforced[0] == 182
    assert reinforced[-1] == 0
    assert len(reinforced) > max(500, len(original)*5)
