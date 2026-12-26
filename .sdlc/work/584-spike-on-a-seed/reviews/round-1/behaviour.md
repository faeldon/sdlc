VERDICT: PASS

## Notes

The `checks.md` check, *The spike is documented*, is the only one. I read it and did not run it. I expect it to pass. Grepping the same phrases myself, each found exactly one match.
- The factory README has the skill's bullet, `.sdlc/reports/spikes/<id>/`, `runs/spike.jsonl each spike run` and "A change's spike rows".
- `docs/REFERENCE.md` has `sdlc.py branch-figures` and `seed_kept=`.
- `guide/process.md` names `/sdlc-factory:spike`.
- `AGENTS.md` has "Eleven, each a named exception", `(`cmd_spike()`)` and "`decide`, `instruct` and `spike`".

I did not run the wider suite. The gate record `build/round-1.gate.md` says GATE: PASS (`./check.sh --round --remote`, exit 0).

Cleanup is left to you: the scratch repo is still in `$TMPDIR`, as `tmp.CvfZSMLS53`. The safety check refused my `rm -rf` of it, so I left it alone.

## Evidence

- **Tests:** `tests/test_factory_spike.py`, run with `pytest -n` at `SDLC_CPUS`, gave 37 passed. They cover the states, each `--begin` refusal, resume, a spike never read as a change, `--check` holding the pool slots, the `--question` preview and refusals, and the end.
- **End-to-end path:** I ran `factory.py spike` by hand in a scratch git host with one idea seed, `2026-12-04-34`.
  - With no flag it printed `state: none`.
  - `--begin` first refused, because my own session has `SDLC_FACTORY_AGENT_SESSION` set. That refusal is what R4 asks for. After I unset the variable it exited 0.
  - `--begin` then made the worktree `.claude/worktrees/spike-2026-12-04-34` on branch `sdlc-spike/2026-12-04-34`, at the base tip. It printed the entry, the notes path with `exists: false`, the `--check` command and the heading `## From a spike, <date>`.
  - I wrote `findings.md`, and `--question` printed the question, the four answers and the preview. The preview was the section exactly as it would be appended, with the `> From a spike session…` line, the notes path, what it removes and `thrown_away: 0`.
  - `--end` exited 0. It created the notes file with the `# <id> — <title>` header and appended the section. It removed the worktree and branch, and `git worktree list` and `git branch` showed only `main`. `state.json`, `findings.md` and `shown` were gone, and `records.jsonl` stayed with one row.
  - The row had only `seed`, `started`, `ended`, `kept`, `base`, `figures` and `why`. With no transcripts, `figures` was null and `why` said so, as R13 describes.
