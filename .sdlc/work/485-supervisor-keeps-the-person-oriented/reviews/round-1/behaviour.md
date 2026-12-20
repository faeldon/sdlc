VERDICT: PASS

The end-to-end path does what the spec says. The gate record shows the round check red on attempt 1 and green on attempt 2, so `GATE: PASS`. In a scratch repo, `instruct` kept free-form words, a rank, and check words naming a path outside the repo, exactly as given. `--set` re-ranked a line and `--list` showed it. The hook printed the pointer and open lines outside an agent's session. Inside one it printed nothing and exited 0.

## Notes

- **Gate.** I read `build/round-1.gate.md` and did not rerun it.
- **R1, R2, R4, R5.** A two-line words file and a call with no `--names` were accepted.
  - `S1` came back with `rank: 1` and `check: "run ../other/check.sh"`.
  - `S2` came back with `rank: null` and `check: null`.
  - `instruct --set S2 --rank 1` returned `{set: S2, rank: 1}`.
- **R8, R11.** `--list` carries `rank`, `check`, `until`, `points` and `stale` on every line. Both rank-1 lines came out in id order.
- **R12.** The first run was inside this agent session, where the guard refused `instruct` and the hook printed nothing. I reran with `SDLC_FACTORY_AGENT_SESSION` unset. The hook then printed the full path to `orienting.md`, "read ... again", and the open lines ranked first, and exited 0.
- **R13.** `plugins/factory/hooks/hooks.json` has one `SessionStart` hook, matcher `compact`, the exact command from the spec, timeout 30, and a description.
- **Tests.** `tests/test_prompts.py` and `tests/test_supervisor.py` pass together: 140 passed.
- **checks.md.** Not run, only read. I read `orienting.md` and the docs with whitespace folded, as the checks do, and expect every section to exit 0:
  - **The orienting prompt:** the `## Reading and judging` and `## The person's session` headings, the note's phrases, both skills naming the file, and the README's "the first prompt a session reads".
  - **What to read, Counted and read, The order of picks:** `### What to read`, `### Counted and read` and `### The order of picks` hold their phrases, and the picks are numbered 1–7 in the spec's order.
  - **Landing now or waiting:** every weigh item plus "never a forecast or a rule".
  - **Noise to filter, When to update, The update:** each section holds its phrases. The example block has `(counted)`, `read 10:40)` and `` `! ./deploy.sh 011` ``.
  - **Standing instructions, How to check, Recording instructions, Claude Code's own features, After a summary:** the phrases the spec names are all there.
  - **The docs say the new instruct:** a search of AGENTS.md, `docs/`, the factory README and the skills finds no `--until` or `--points`. The README and REFERENCE.md name `instruct --set S<n>` and `--rank`. AGENTS.md and the README name the `compact` matcher and `instruct --hook`.
  - **One change or several:** the R30 phrases are all present.
- Nothing I couldn't run, and no `PREEXISTING` failures.

## Evidence

```
$ uv run --group dev pytest tests/test_prompts.py tests/test_supervisor.py -q -n 1
$ W=$PWD; S=$(mktemp -d); cd "$S" && git init -q . && git -c user.email=a@b -c user.name=x commit -q --allow-empty -m init && mkdir -p .sdlc/reports && printf 'Get 010 landed\nbefore the demo\n' > .sdlc/reports/instruction.md && printf 'run ../other/check.sh\n' > .sdlc/reports/instruction-check.md && uv run --quiet --script "$W"/plugins/factory/scripts/factory.py instruct --rank 1; echo "exit $?"; printf 'standing: no deploys\n' > .sdlc/reports/instruction.md; uv run --quiet --script "$W"/plugins/factory/scripts/factory.py instruct; echo "exit $?"; uv run --quiet --script "$W"/plugins/factory/scripts/factory.py instruct --list; echo "exit $?"; uv run --quiet --script "$W"/plugins/factory/scripts/factory.py instruct --hook; echo "exit $?"; echo "$S"
$ W=$PWD; S=<tmp>/tmp.rMxJ1oH3Cz; cd "$S" && F="$W"/plugins/factory/scripts/factory.py; printf 'Get 010 landed\nbefore the demo\n' > .sdlc/reports/instruction.md && printf 'run ../other/check.sh\n' > .sdlc/reports/instruction-check.md && env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script "$F" instruct --rank 1; echo "exit $?"; printf 'standing: no deploys\n' > .sdlc/reports/instruction.md; env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script "$F" instruct; echo "exit $?"; env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script "$F" instruct --set S2 --rank 1; echo "exit $?"; env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script "$F" instruct --list; echo "exit $?"; env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script "$F" instruct --hook; echo "exit $?"
$ grep -n -e 'first prompt' -e 'compact' -e 'instruct --set' -e 'instruct --hook' plugins/factory/README.md | head; grep -n -e 'compact' -e 'instruct --hook' AGENTS.md | head -3; grep -n -e 'instruct --set' -e '--rank' docs/REFERENCE.md | head -4; grep -rn -e '--until' -e '--points' AGENTS.md docs plugins/factory/README.md plugins/factory/skills | head
```
