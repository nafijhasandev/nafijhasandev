"""Generate the original contribution shooter with a custom neon renderer."""

import argparse
import json
import os
import random
import subprocess
from pathlib import Path

from gh_space_shooter.github_client import GitHubClient
from gh_space_shooter.game import animator as engine
from gh_space_shooter.game.strategies.random_strategy import RandomStrategy
from neon.renderer import NeonRenderer
from neon.export import save_gif
from neon.calendar import month_labels
from neon.formation import reinforced_calendar


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--username", default="nafijhasandev")
    parser.add_argument("--output", default="build/game.gif")
    parser.add_argument("--preview")
    parser.add_argument("--data", help="Use saved contribution JSON for offline verification")
    args = parser.parse_args()
    if args.data:
        data = json.loads(Path(args.data).read_text(encoding="utf-8"))
    else:
        token = os.environ.get("GH_TOKEN") or subprocess.check_output(
            ["gh", "auth", "token"], text=True).strip()
        with GitHubClient(token) as client:
            data = client.get_contribution_graph(args.username)
    # Reproducible visuals for unchanged contribution data.
    random.seed(json.dumps(data, sort_keys=True))
    NeonRenderer.username = data["username"]
    NeonRenderer.total_contributions = data["total_contributions"]
    NeonRenderer.calendar_months = month_labels(data)
    battle, added = reinforced_calendar(data)
    engine.Renderer = NeonRenderer
    animation = engine.Animator(battle, RandomStrategy(), fps=25)
    # Keep the original simulation, but display each moving frame 25% longer.
    animation.frame_duration = 100
    count = save_gif(animation.generate_frames(), args.output,
                     animation.frame_duration, args.preview)
    print(f"Saved {args.output}: {count} frames, {data['total_contributions']} real contributions, "
          f"{added} arcade reinforcements, about {(max(0, count-2)*100+2600)/1000:.1f}s per loop")


if __name__ == "__main__":
    main()
