#!/usr/bin/env bash
set -euo pipefail

# A separate generated branch keeps daily GIF commits out of main's history.
asset_dir="${RUNNER_TEMP:?}/neon-shooter-assets"
if git ls-remote --exit-code --heads origin game-assets >/dev/null; then
  git fetch origin game-assets
  git worktree add --detach "$asset_dir" FETCH_HEAD
else
  git worktree add --detach "$asset_dir" HEAD
  git -C "$asset_dir" switch --orphan game-assets
fi

cp build/game.gif "$asset_dir/game.gif"
git -C "$asset_dir" config user.name 'github-actions[bot]'
git -C "$asset_dir" config user.email '41898282+github-actions[bot]@users.noreply.github.com'
git -C "$asset_dir" add game.gif
if ! git -C "$asset_dir" diff --cached --quiet; then
  git -C "$asset_dir" commit -m 'Update neon contribution shooter'
  git -C "$asset_dir" push origin HEAD:refs/heads/game-assets
fi
