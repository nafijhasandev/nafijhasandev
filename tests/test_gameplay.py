import random
from gh_space_shooter.game import animator as engine
from gh_space_shooter.game.renderer import Renderer
from gh_space_shooter.game.strategies.random_strategy import RandomStrategy
from neon.renderer import NeonRenderer


def trace(renderer_type, data, monkeypatch):
    history = []

    class Recorder(renderer_type):
        def render_frame(self):
            state = self.game_state
            history.append((
                state.ship.x, state.ship.target_x, state.ship.shoot_cooldown,
                tuple((enemy.x, enemy.y, enemy.health) for enemy in state.enemies),
                tuple((bullet.x, bullet.y) for bullet in state.bullets),
                tuple((effect.x, effect.y, effect.elapsed_time, tuple(effect.particle_angles))
                      for effect in state.explosions),
                tuple(tuple(star.items()) for star in state.starfield.stars),
            ))
            return super().render_frame()

    monkeypatch.setattr(engine, "Renderer", Recorder)
    random.seed(730)
    for _ in engine.Animator(data, RandomStrategy(), fps=25).generate_frames():
        assert len(history) < 10000, "Simulation failed to finish"
    return history


def test_neon_keeps_entire_original_gameplay_trace(contributions, monkeypatch):
    original = trace(Renderer, contributions, monkeypatch)
    neon = trace(NeonRenderer, contributions, monkeypatch)
    assert len(original) > 30
    assert neon == original
    assert neon[-1][3] == ()
