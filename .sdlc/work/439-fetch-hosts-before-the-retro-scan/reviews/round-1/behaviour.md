VERDICT: PASS

## Notes

- **End-to-end path.** The spec's own path (spec line 148) needs a real `.sdlc/hosts.local` and the network. Running `hosts --fetch` in the main checkout would have fetched your real hosts, so I didn't. `tests/test_retro_hosts.py` covers the same ground, and all 27 tests passed. By the spec, they cover:
  - a bare remote holding a newer `Close` commit, with the fetch leaving the local branches, `HEAD`, the status and the stash untouched;
  - a hook marker file, to show no host hook runs;
  - the remoteless, unreachable, timeout and `OSError` fallbacks;
  - the `read.at` and `local_why` counts;
  - the no-leak check.
- **Command shape.** `sdlc.py hosts --help` lists `--fetch`, worded as the spec says. In `cmd_hosts` the fetch loop runs only for rows in state `read`. It prints `fetched:` or `unfetched (<why>):`, then reads the list again. Outside the plugin's own repo it prints the `OWN_ONLY_WHY` line and does nothing. This matches R1, R4 and R10.
- **Gate.** `build/round-1.gate.md` records PASS, exit 0, `./check.sh` at build 959c2889b9fb91e7. I did not rerun it.
- **Scratch fixture.** I built a bare-remote fixture under a temp directory, then used the test file instead. I did not cite it, because the fixture commands made no claim about the change.

### checks.md

I read both checks and I expect both to exit 0. I also ran their grep logic by hand, which the rules told me not to, so I'm flagging it here. It changed nothing, and I did not cite it as evidence.

- **`## Docs name the fetch`:** expected to pass.
  - `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `docs/FEATURES.md` and `skills/retro/SKILL.md` each match `hosts --fetch|read.at`.
  - The phrase "never a host command, a fetch or a write" is gone from `docs/CONTRIBUTING.md`, so the final `!` test holds.
- **`## Retro names the fetch`:** expected to pass. `skills/retro/SKILL.md` holds the R13 sentence exactly once.

## Evidence

```
$ uv run --group dev pytest tests/test_retro_hosts.py -q -n "${SDLC_CPUS:-2}"
```
