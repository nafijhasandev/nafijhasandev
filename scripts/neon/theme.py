"""Color and layout settings; all simulation settings belong to the engine."""

from gh_space_shooter.game.render_context import RenderContext

CYAN = (69, 230, 255)
PURPLE = (174, 127, 255)
PINK = (255, 96, 183)
GOLD = (255, 210, 99)
INK = (9, 12, 29)
TEXT = (231, 240, 255)
MUTED = (143, 161, 199)
COLORS = (CYAN, PURPLE, PINK, GOLD)


def context():
    return RenderContext(
        cell_size=12, cell_spacing=4, padding=32,
        background_color=INK, grid_color=(25, 32, 58),
        ship_color=CYAN, bullet_color=GOLD,
        enemy_colors=dict(enumerate(COLORS, start=1)),
    )
