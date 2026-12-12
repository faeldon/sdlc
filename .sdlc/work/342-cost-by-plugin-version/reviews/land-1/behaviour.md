VERDICT: PASS

The rebased change does what the intent's Approach describes. `retro` runs end to end, the report shows the new table after the per-tier one, and I found nothing to change and no decision to raise.

I ran `retro` from this branch (`770e58ac`) and from the base commit (`9f20a037`) on scratch clones:

- **Current window:**
  - `per_version` has one group per tier, both 1.14.1: Tier 1 is n 1 at $1.2606, and Tier 2 is n 5 with median $12.3945.
  - The report shows "By plugin version at close:" with a "Plugin at close" column, after the tier table.
- **The intent's window** (the clone's `main` at `6fb91754^`):
  - `per_change` is Tier 1 n 22 with median $4.6421, and Tier 2 n 24 with median $9.7002. These match the intent's $4.64 and $9.70.
  - Tier 1 splits into 1.13.0 (n 21, median $4.708) and 1.14.1 (n 1, $2.4109).
  - Tier 2 splits into 1.13.0 (n 21, $10.9275), 1.14.0 (n 2, $8.3205) and 1.14.1 (n 1, $7.3672).
- **Unchanged figures:** in both windows, every `cost` key other than `per_version` equals the base script's output. Each tier's group totals add up to `per_change`'s, for both dollars and minutes.

## Notes
- **Checks:** the change folder has no `checks.md`, so there were no acceptance checks to assess. It is Tier 1 with no spec, so I ran the closest path to the intent's Approach.
- **Gate:** I found no gate record for this landing round in `build/`. The latest there is `build/round-2.gate.md`, a `GATE: PASS` with `Scope: round`. I did not run the gate or the whole suite.
- **`mixed`, `unrecorded` and the no-version line:** neither window showed such a group, so these rest on the two named tests, which pass.
- **Decisions:** D1 and D2 in `decisions.md` are both answered (split by version at close), and the report's heading and column say "at close".
- **Scratch setup:** everything is under `${TMPDIR%/}/bh342land`.
  - I wrote two helper scripts there with a heredoc. `tools/nohost.py` removes `[retro]` from a clone's config, so no host command runs, and sets the archive target to `none`, so no tracker is called.
  - `tools/cmp.py` compares the two JSON outputs' `cost` and sums the version groups per tier.
- **One background run:** the first run of this branch's `retro` on the older window passed the 120s default and the harness moved it to the background. It finished with exit 0, and I reran the same command in the foreground; the figures above come from the rerun.

## Evidence

$ S="${TMPDIR%/}/bh342land"; git clone -q "$(pwd)" "$S/repo" && git -C "$S/repo" checkout -q -B main 770e58ac && git -C "$S/repo" worktree add -q --detach "$S/base" 9f20a037 && git -C "$S/repo" log -1 --format='%h %s %D'

$ S="${TMPDIR%/}/bh342land"; python3 -I "$S/tools/nohost.py" "$S/repo" && git -C "$S/repo" diff --stat

$ S="${TMPDIR%/}/bh342land"; W="$(pwd)"; cd "$S/repo" && uv run --quiet --script "$W/scripts/sdlc.py" retro --metrics > "$S/new.json"

$ S="${TMPDIR%/}/bh342land"; cd "$S/repo" && uv run --quiet --script "$S/base/scripts/sdlc.py" retro --metrics > "$S/old.json"

$ S="${TMPDIR%/}/bh342land"; python3 -I "$S/tools/cmp.py" "$S"

$ S="${TMPDIR%/}/bh342land"; W="$(pwd)"; cd "$S/repo" && uv run --quiet --script "$W/scripts/sdlc.py" retro --report > "$S/report.md"

$ S="${TMPDIR%/}/bh342land"; grep -n -A26 '^## Cost' "$S/report.md"

$ S="${TMPDIR%/}/bh342land"; git clone -q "$(pwd)" "$S/past" && git -C "$S/past" checkout -q -B main '6fb91754^' && python3 -I "$S/tools/nohost.py" "$S/past" && git -C "$S/past" log -1 --format='%h %s' main

$ S="${TMPDIR%/}/bh342land"; W="$(pwd)"; cd "$S/past" && uv run --quiet --script "$W/scripts/sdlc.py" retro --metrics > "$S/new.json"

$ S="${TMPDIR%/}/bh342land"; cd "$S/past" && uv run --quiet --script "$S/base/scripts/sdlc.py" retro --metrics > "$S/old.json"

$ uv run --group dev pytest -q tests/test_retro.py::test_retro_splits_cost_per_change_by_plugin_version tests/test_retro.py::test_the_cost_section_shows_the_split_by_plugin_version
