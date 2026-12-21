"""A neon presentation layer around the original space shooter simulation."""

from PIL import Image, ImageDraw, ImageFont, ImageFilter
from gh_space_shooter.game.renderer import Renderer
from . import sprites, theme


class NeonRenderer(Renderer):
    username = "nafijhasandev"
    total_contributions = 0
    calendar_months = ()

    def __init__(self, game_state, render_context, watermark=False):
        super().__init__(game_state, theme.context(), watermark)
        self.initial_enemies = len(game_state.enemies)
        self.title_font = ImageFont.load_default(size=26)
        self.body_font = ImageFont.load_default(size=13)
        self.small_font = ImageFont.load_default(size=11)
        self.stage = self._stage_background()
        self.shell = self._shell()

    def _stage_background(self):
        stage = Image.new("RGB", (self.width, self.height), theme.INK)
        glow = Image.new("RGB", stage.size)
        draw = ImageDraw.Draw(glow)
        draw.ellipse((-180, -140, 380, 220), fill=(12, 41, 56))
        draw.ellipse((540, -150, 1060, 260), fill=(39, 15, 59))
        background = Image.blend(stage, glow.filter(ImageFilter.GaussianBlur(65)), .65)
        draw = ImageDraw.Draw(background)
        for column, month in self.calendar_months:
            x, _ = self.context.get_cell_position(column, 0)
            draw.text((x, 10), month, font=self.small_font, fill=theme.MUTED)
        return background

    def _shell(self):
        shell = Image.new("RGB", (self.width+64, self.height+172), theme.INK)
        draw = ImageDraw.Draw(shell)
        for index, color in enumerate(theme.COLORS):
            left = index * shell.width // 4
            draw.rectangle((left, 0, (index+1)*shell.width//4, 3), fill=color)
        draw.text((32, 21), "CONTRIBUTION / ARCADE", font=self.small_font, fill=theme.CYAN)
        draw.text((32, 41), "NEON SPACE SHOOTER", font=self.title_font, fill=theme.TEXT)
        draw.text((shell.width-32, 28), f"@{self.username}", anchor="ra",
                  font=self.body_font, fill=theme.PINK)
        draw.text((shell.width-32, 52), f"{self.total_contributions:,} contributions / last year",
                  anchor="ra", font=self.small_font, fill=theme.MUTED)
        draw.rounded_rectangle((30, 91, self.width+33, self.height+96),
                               radius=12, outline=(67, 64, 109), width=2)
        return shell

    def render_frame(self):
        state = self.game_state
        overlay = Image.new("RGBA", self.stage.size)
        draw = ImageDraw.Draw(overlay)
        # Preserve the empty-day grid so sparse contribution graphs remain legible.
        for week in range(52):
            for day in range(7):
                x, y = self.context.get_cell_position(week, day)
                draw.rounded_rectangle((x, y, x+12, y+12), radius=3,
                                       fill=(36, 43, 75, 95))
        sprites.starfield(draw, state.starfield, self.context)
        for target in state.enemies:
            sprites.enemy(draw, target, self.context)
        for explosion in state.explosions:
            sprites.explosion(draw, explosion, self.context)
        for bullet in state.bullets:
            sprites.bullet(draw, bullet, self.context)
        sprites.ship(draw, state.ship, self.context)
        stage = Image.alpha_composite(self.stage.convert("RGBA"), overlay).convert("RGB")
        result = self.shell.copy()
        result.paste(stage, (32, 94))
        draw = ImageDraw.Draw(result)
        cleared = self.initial_enemies - len(state.enemies)
        footer_y = self.height + 111
        label = "SECTOR CLEAR" if not state.enemies else "AUTO PILOT / 50%+ GRID / ARCADE REINFORCEMENTS"
        draw.text((32, footer_y), label, font=self.small_font, fill=theme.CYAN)
        draw.text((result.width-32, footer_y), f"TARGETS CLEARED  {cleared:03}/{self.initial_enemies:03}",
                  anchor="ra", font=self.small_font, fill=theme.TEXT)
        bar_width = result.width - 64
        draw.rounded_rectangle((32, footer_y+22, result.width-32, footer_y+26),
                               radius=2, fill=(30, 38, 66))
        progress = cleared / self.initial_enemies if self.initial_enemies else 1
        if progress:
            draw.rounded_rectangle((32, footer_y+22, 32+bar_width*progress, footer_y+26),
                                   radius=2, fill=theme.CYAN)
        draw.text((32, footer_y+38), "TARGET STRENGTH", font=self.small_font,
                  fill=theme.MUTED)
        for index, color in enumerate(theme.COLORS):
            left = 200 + index * 70
            draw.rounded_rectangle((left, footer_y+38, left+8, footer_y+46),
                                   radius=2, fill=color)
            draw.text((left+14, footer_y+36), str(index+1), font=self.small_font,
                      fill=theme.MUTED)
        draw.text((result.width-32, footer_y+38), "DAILY REFRESH / GITHUB ACTIONS",
                  anchor="ra", font=self.small_font, fill=theme.MUTED)
        return result
