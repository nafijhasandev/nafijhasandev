import copy
import random
from gh_space_shooter.game.game_state import GameState
from neon.renderer import NeonRenderer
from neon.theme import context


def test_rendering_has_no_simulation_or_random_side_effects(contributions):
    state = GameState(contributions)
    renderer = NeonRenderer(state, context())
    before = copy.deepcopy(state.__dict__)
    random_state = random.getstate()
    first = renderer.render_frame()
    second = renderer.render_frame()
    assert first.tobytes() == second.tobytes()
    assert random.getstate() == random_state
    assert [(enemy.x, enemy.y, enemy.health) for enemy in state.enemies] == [
        (enemy.x, enemy.y, enemy.health) for enemy in before["enemies"]]
    assert state.ship.__dict__ | {"game_state": None} == before["ship"].__dict__ | {"game_state": None}
    assert state.bullets == []
    assert state.explosions == []


def test_empty_calendar_can_render(contributions):
    contributions["weeks"] = []
    renderer = NeonRenderer(GameState(contributions), context())
    frame = renderer.render_frame()
    assert frame.size == (960, 396)
    assert frame.mode == "RGB"
