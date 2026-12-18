VERDICT: PASS

The spec's end-to-end path, `sdlc.py hosts --fetch`, is covered by the change's own tests, and they all pass. I ran no live `hosts --fetch`. The main checkout's `.sdlc/hosts.local` may list real host repos, so a run from this worktree could have fetched them.

The tests built scratch repos and a bare remote. They cover each case the spec asks for:
- a fetched host read at its remote-tracking ref;
- a host ahead of its remote read at its local base;
- remoteless, unreachable, timeout and `OSError` fallbacks, each printing its own word;
- no local branch moving, even with a `refs/heads/*` refspec configured;
- no host hook running;
- `hosts` without `--fetch` running no `git fetch`.

I read the diff in `scripts/retro.py` and `scripts/sdlc.py` against R1–R11:
- **Fetch:** `fetch_host()` uses one explicit refspec into `refs/remotes/`, plus `--refmap=`, `core.hooksPath` pointing at an empty folder, `--no-tags`, `GIT_TERMINAL_PROMPT=0` and a timeout.
- **Reading:** `_read_at()` reads at the remote only when the tracking ref holds every local commit.
- **Output:** `read.at`, `local_why` and the report sentence are present.

## Notes

- `## Docs name the fetch`: I expect it to pass. Each of the five docs matches `hosts --fetch` or `read.at`, and `docs/CONTRIBUTING.md` no longer contains "never a host command, a fetch or a write".
- `## Retro names the fetch`: I expect it to pass. `skills/retro/SKILL.md` holds the exact sentence.
- The gate's record, `build/land-1.gate.md`, is `GATE: PASS`. I did not rerun the gate or the whole suite.
- Nothing was left unrun.

## Evidence

```
$ uv run --group dev pytest tests/test_retro_hosts.py tests/test_windows.py -q -n "${SDLC_CPUS:-2}"
$ for f in AGENTS.md docs/CONTRIBUTING.md docs/REFERENCE.md docs/FEATURES.md skills/retro/SKILL.md; do echo $f; tr -s '[:space:]' ' ' < $f | grep -cE 'hosts --fetch|read\.at'; done; tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -cF 'never a host command, a fetch or a write'; tr -s '[:space:]' ' ' < skills/retro/SKILL.md | grep -cF "host repo(s) read at their local base: run sdlc.py hosts --fetch in a terminal before the next retrospective to read them at their remote's."
```
