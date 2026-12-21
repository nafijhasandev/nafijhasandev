"""Cosmetic sprite drawing. Never mutate game objects or consume randomness."""

import math
from gh_space_shooter.constants import SHIP_POSITION_Y
from .theme import CYAN, PINK, GOLD, TEXT, COLORS


def enemy(draw, target, context):
    x, y = context.get_cell_position(target.x, target.y)
    color = context.enemy_colors[target.health]
    size = context.cell_size
    draw.rounded_rectangle((x-2, y-2, x+size+2, y+size+2), radius=4,
                           fill=(*color, 30))
    draw.rounded_rectangle((x, y, x+size, y+size), radius=3, fill=color)
    draw.line((x+3, y+2, x+size-3, y+2), fill=(*TEXT, 180))
    draw.rectangle((x+3, y+5, x+4, y+7), fill=(15, 20, 43))
    draw.rectangle((x+8, y+5, x+9, y+7), fill=(15, 20, 43))


def ship(draw, player, context):
    x, y = context.get_cell_position(player.x, SHIP_POSITION_Y)
    x += context.cell_size // 2
    draw.ellipse((x-20, y-8, x+20, y+25), fill=(*CYAN, 22))
    draw.polygon(((x, y-5), (x-17, y+13), (x-5, y+10),
                  (x, y+15), (x+5, y+10), (x+17, y+13)), fill=CYAN)
    draw.polygon(((x-12, y+10), (x-17, y+13), (x-5, y+10)), fill=PINK)
    draw.polygon(((x+12, y+10), (x+17, y+13), (x+5, y+10)), fill=PINK)
    draw.polygon(((x, y-2), (x-3, y+7), (x+3, y+7)), fill=TEXT)
    draw.polygon(((x-3, y+14), (x, y+23), (x+3, y+14)), fill=GOLD)


def bullet(draw, shot, context):
    x, y = context.get_cell_position(shot.x, shot.y)
    x += context.cell_size // 2
    y += context.cell_size // 2
    draw.rounded_rectangle((x-4, y-7, x+4, y+14), radius=3, fill=(*CYAN, 30))
    draw.rectangle((x-1, y+5, x+1, y+12), fill=(*PINK, 100))
    draw.rectangle((x-1, y-4, x+1, y+5), fill=GOLD)
    draw.line((x, y-5, x, y+2), fill=TEXT, width=1)


def explosion(draw, effect, context):
    progress = effect.elapsed_time / effect.duration
    alpha = int(255 * (1-progress))
    x, y = context.get_cell_position(effect.x, effect.y)
    x += context.cell_size // 2
    y += context.cell_size // 2
    radius = effect.max_radius * progress
    draw.ellipse((x-radius, y-radius, x+radius, y+radius),
                 outline=(*GOLD, alpha // 2), width=1)
    for index, angle in enumerate(effect.particle_angles):
        px = x + radius * math.cos(angle)
        py = y + radius * math.sin(angle)
        size = max(1, int(3 * (1-progress)))
        color = COLORS[index % len(COLORS)]
        draw.rectangle((px-size, py-size, px+size, py+size), fill=(*color, alpha))


def starfield(draw, field, context):
    for index, star in enumerate(field.stars):
        x, y = context.get_cell_position(star["x"], star["y"])
        x, y = int(x), int(y)
        color = COLORS[index % len(COLORS)]
        alpha = int(180 * star["brightness"])
        size = star["size"]
        draw.rectangle((x, y, x+size-1, y+size-1), fill=(*color, alpha))
