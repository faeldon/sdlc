#!/bin/sh
# build.sh <changes> <dir>: a scratch repo at <dir>, new, for `sdlc.py board` to show. Each folder
# of <changes> becomes a change on its own branch, in its own worktree under .claude/worktrees/;
# a `runs/step.md` saying `SINCE: @NOW@` gets the build's time there, so a mend reads as running,
# as a `runs/spec-writer.sessions` does by its copy's mtime, so a spec-writer with no cost row runs;
# and each change `gates` names gets a current hand-gate record (`sdlc.py gate`) that passes or
# fails as it says; a round's gate record, and a patch round's records, a change carries are
# vouched as the factory vouches each.
# The commits are the scratch repo's alone, by a `fixture` identity; <changes> is only read. The
# board fixture's data for the UI review (`[ui] fixture` in .sdlc/factory.toml), and for
# tests/test_board.py.
set -eu
changes=$(cd "$1" && pwd)
dir=$2
here=$(cd "$(dirname "$0")" && pwd)
sdlc="$here/../../../scripts/sdlc.py"
if [ -e "$dir" ]; then
  echo "build.sh: $dir already exists; it builds only a new repo" >&2
  exit 1
fi

g() {
  git -c user.name=fixture -c user.email=fixture@example.invalid -c commit.gpgsign=false "$@"
}

mkdir -p "$dir/.sdlc"
cd "$dir"
g init -q -b main
# The hand gate fails where a change leaves a RED file, and passes elsewhere.
printf '[commands]\ncheck = "test ! -e RED"\n' > .sdlc/config.toml
printf '.claude/\n' > .gitignore
printf '# Drafts\n\nA repo whose board shows a change in every state.\n' > README.md
# The register the header counts (287), committed as the base branch holds it.
if [ -f "$changes/inbox.md" ]; then
  mkdir -p .sdlc/work
  cp "$changes/inbox.md" .sdlc/work/inbox.md
fi
g add -A
g commit -q -m "A repo of drafts"
# A seed group being drafted before any change exists (287): its private folder, under a
# .sdlc/reports/ that ignores itself, its spec-writer session started now, so it reads as running.
if [ -f "$changes/seed-entry.md" ]; then
  seed=.sdlc/reports/seeds/2026-11-20-1
  mkdir -p "$seed/runs"
  printf '*\n' > .sdlc/reports/.gitignore
  cp "$changes/seed-entry.md" "$seed/entry.md"
  cp "$changes/seed-intent.md" "$seed/intent.md"
  printf 'fixture-spec-session\n' > "$seed/runs/spec-writer.sessions"
fi

# A gate record a change carries (`build/round-<n>.gate.md`, `build/land-<n>.gate.md`,
# `build/patch-<k>.gate.md`), and a patch round's ask, done, stop and aside records, are vouched in
# the factory's records ledger, as the factory vouches each one it writes: a line of its change,
# its path in the folder and its text's sha256.
ledger="$(g rev-parse --path-format=absolute --git-common-dir)/sdlc-factory-records.jsonl"
digest() {
  if command -v sha256sum > /dev/null 2>&1; then sha256sum "$1"; else shasum -a 256 "$1"; fi |
    cut -d ' ' -f 1
}

for src in "$changes"/[0-9]*-*/; do
  name=$(basename "$src")
  tree=".claude/worktrees/$name"
  g worktree add -q -b "$name" "$tree" main
  mkdir -p "$tree/.sdlc/work"
  cp -R "${src%/}" "$tree/.sdlc/work/$name"
  work="$tree/.sdlc/work/$name"
  for record in "$work"/build/*.gate.md "$work"/build/patch-*.ask.md "$work"/build/patch-*.done.md \
    "$work"/build/patch-*.stop.md "$work"/build/patch-*.aside.md; do
    [ -f "$record" ] || continue
    printf '{"change": "%s", "record": "build/%s", "sha256": "%s"}\n' \
      "$name" "$(basename "$record")" "$(digest "$record")" >> "$ledger"
  done
  step="$tree/.sdlc/work/$name/runs/step.md"
  if [ -f "$step" ]; then
    sed "s/^SINCE: @NOW@\$/SINCE: $(date -u +%Y-%m-%dT%H:%M:%SZ)/" "$step" > "$step.new"
    mv "$step.new" "$step"
  fi
  verdict=$(sed -n "s/^$name //p" "$changes/gates")
  if [ "$verdict" = fail ]; then
    printf 'red\n' > "$tree/RED"
  fi
  g -C "$tree" add -A
  g -C "$tree" commit -q -m "$name"
  if [ -n "$verdict" ]; then
    (cd "$tree" && uv run --quiet --script "$sdlc" gate "$name" > /dev/null) || true
  fi
done
