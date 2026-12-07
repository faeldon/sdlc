VERDICT: PASS

## Notes

- **Checks:** the change folder has no `checks.md`, so there were no acceptance checks to assess. This is a Tier 1 change with no `spec.md`, so I took the end-to-end path from the intent's Outcome and Approach.
- **End-to-end path:** I ran the rebased change's `status`, `status --all` and `factory.py seed` against a scratch host with the factory enabled.
  - Before any draft, the theme's group names its bug, its two ideas, then its two nits.
  - After drafting a two-seed group, the held seed reads `held by seed 2026-10-03-1's draft`, and `seed` refuses it.
  - The draft's lead names the whole group. `seed` takes that group again and refuses the lead alone.
  - The theme's group then drops the two drafted ideas, and `seed` accepts the remaining bug and two nits.
- **Other cases:** the factory being off, and nits that an open or dropped change names, were covered by the named tests (48 passed), not by the walkthrough.
- **Gate:** I did not run the whole suite. The landing round's record, `build/land-1.gate.md`, shows PASS.
- **Earlier findings:** I did not raise again the points already settled in earlier rounds.
- **Worktree:** the entries `git status` shows are all under the change folder's `build/`, `reviews/` and `runs/`. I wrote only to my scratch directory, `/tmp/b306.vF8L4F`.

## Evidence

$ mktemp -d /tmp/b306.XXXXXX

$ cat > /tmp/b306.vF8L4F/e2e.sh <<'EOF'
P="$1"; H="$2"
mkdir -p "$H/.sdlc/work" "$H/.claude" && cd "$H" || exit 1
printf '.claude/worktrees/\n' > .gitignore
printf '{"enabledPlugins": {"sdlc-factory@sdlc": true}}\n' > .claude/settings.json
{
printf '# Ideas\n\nSeeds, not a backlog.\n\n'
printf '## [2026-10-01-1] [idea] Share drafts\n\nWhy.\nTheme: drafts\n\n'
printf '## [2026-10-02-1] [bug] Saving twice\n\nWhy.\nTheme: drafts\nSeverity: high\n\n'
printf '## [2026-10-03-1] [idea] Sync drafts\n\nWhy.\nTheme: drafts\n\n'
for d in 04 05; do printf '## [2026-10-%s-1] [nit] A small thing %s\n\nTheme: drafts\nPaths: `a.py`\nCost: S\nValue: low\nRaised by: 004-reopen-drafts (correctness)\n\n' $d $d; done
} > .sdlc/work/inbox.md
git init -q -b main && git add -A && git commit -q -m init || exit 1
st() { uv run --quiet --script "$P/scripts/sdlc.py" status "$@"; }
fx() { uv run --quiet --script "$P/plugins/factory/scripts/factory.py" seed "$@"; echo "[seed $* -> exit $?]"; }
echo "=== before any draft"; st --all
echo "=== draft 10-03 with 10-01"; fx 2026-10-03-1 2026-10-01-1
echo "=== status"; st
echo "=== status --all"; st --all
echo "=== held alone"; fx 2026-10-01-1
echo "=== lead alone"; fx 2026-10-03-1
echo "=== lead group again"; fx 2026-10-03-1 2026-10-01-1
echo "=== remaining theme group"; fx 2026-10-02-1 2026-10-04-1 2026-10-05-1
EOF

$ sh /tmp/b306.vF8L4F/e2e.sh "$PWD" /tmp/b306.vF8L4F/host

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_next_up.py tests/test_factory_seed.py::test_status_names_a_seeds_draft_where_seed_refuses_it tests/test_factory_seed.py::test_status_names_build_only_where_seed_takes_it tests/test_skills.py::test_status_reads_next_up_s_two_groups

$ git status --short
