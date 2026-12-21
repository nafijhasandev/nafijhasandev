# Neon contribution shooter

This profile displays a looping GIF based on **nafijhasandev**'s real GitHub contributions,
with arcade reinforcements filling at least **50% of the arena** (182 of 364 cells).
Real contribution counts and existing enemy strengths are preserved. Extra arcade
enemies occupy empty cells and are not counted as GitHub contributions.
GitHub READMEs display the animation automatically; it does not require clicking or JavaScript.

The simulation is `czl9707/gh-space-shooter` **2.0.5**. The weighted random targeting,
movement, cooldowns, contribution strength, collisions, and victory behavior stay in
the original engine. The visual layer adds a denser initial formation and plays
moving frames 25% longer (100 ms each), producing a much longer battle.

## Generate locally

Use Python 3.12 or newer and an authenticated GitHub CLI, or set `GH_TOKEN`.

```sh
python -m pip install -r scripts/requirements.txt
python scripts/generate_game.py --output build/game.gif --preview build/preview.png
python scripts/verify_game.py build/game.gif
```

No personal token is stored in this repository. GitHub Actions uses its built-in token.

## Automatic refresh

`Update neon shooter` runs daily at **00:23 UTC**, manually, and when the generator changes.
Its GIF is published to the `game-assets` branch. The profile image reads that branch
directly, so scheduled refreshes do not add commits to `main`.

The publisher uses ordinary fast-forward pushes and never rewrites existing history.
The generated branch contains only `game.gif`.

## Verify the game

```sh
python -m pip install -r scripts/requirements-dev.txt
python -m pytest -q
```

The parity test compares every simulation frame with the original renderer using
the same random seed, including ship movement, enemies, bullets, explosions and stars.
The image tests also check looping GIF output and empty contribution calendars.

![Neon shooter preview](../assets/game-preview.png)
