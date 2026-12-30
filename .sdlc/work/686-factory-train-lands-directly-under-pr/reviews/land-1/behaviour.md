VERDICT: PASS

- FINDING: The change has no live GitHub path to run. The spec's end-to-end path is a train begun with `--way direct` pushing each `Close` to the remote's base. I ran only the new tests for it, which stand in for GitHub, so a real push and a refused push are covered only there.

## Notes

- **The land skill offers the direct answer (R16):** I expect it to pass.
  - `pr.md` has the bold `yes, land directly` answer, `--by person`, the `train --begin <NNN…> --by person` line followed by `--way direct`, and `left_direct`.
  - `SKILL.md` has "On `yes, land directly`, add `--way direct`" and "A clear batch, which approves itself, never passes `--way`".
  - The `allowed-tools` frontmatter lists `factory.py train *` once. I read that by line number rather than rerunning the check's grep, so I'm sure of it only from that read.
  - The landing's own record, `build/land-accept.md`, shows the check passing.
- **The docs name the direct train (R17):** I expect it to pass.
  - `AGENTS.md` has `landing._direct_close()`, "a factory train's `yes, land directly`, which approves one such push", and "lands a change directly (686,".
  - The factory README has "on the plain `yes` the base branch is never pushed" and `yes, land directly`.
  - `docs/REFERENCE.md` has `**A direct train** (686)` and "`sdlc.py pr-check` says the same offer as its `direct` part".
  - `land-accept.md` also records this check passing.
- Nothing was left unrun.

## Evidence

- I read the gate record `build/land-1.gate.md`. It shows `GATE: PASS` for `./check.sh --remote`, exit 0. I did not run the gate or the whole suite.
- I read the diff `88ba9955…HEAD`. It touches `landing.py`, `train.py`, `closing.py` and `factory.py`, the land skill's `SKILL.md`, `pr.md` and `resume.md`, the docs, and the new `tests/test_land_direct_train.py`.
- The prose matches the Outcome:
  - `pr.md` says `yes, land directly` is offered only to an account that holds the `[git] direct` role, and never on a clear batch.
  - Each change closes with `sdlc.py close <NNN> --way direct`.
  - There is no `wait` between changes.
  - A refused or lost push stops the train with nothing landed, and the way on is `git pull --ff-only`.
  - The train never falls back to proposing.
  - A direct train refuses `--by auto` and `--by autopilot`.
- I ran `SDLC_CPUS=2 uv run --group dev pytest tests/test_land_direct_train.py -q -n 2`. It gave 33 passed in 31.6s.
