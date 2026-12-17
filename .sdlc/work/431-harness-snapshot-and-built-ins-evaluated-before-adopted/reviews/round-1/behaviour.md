VERDICT: PASS

- FINDING: In the person's recorded init event (2.1.351), `command:ship` and `command:steward` are absent from `slash_commands` and `skills`. The other markers are present: `code-review`, `security-review`, `simplify`, `schedule` and the `Workflow` tool. Those two markers will report `present: false` and propose no evaluate seed on this install. The spec says this is expected for a plan or region gap, or a misspelt marker. Check the spelling when you run `harness --probe`.
- FINDING: `tests/fixtures/harness-init.jsonl` is a neutralised reduction of the capture, not the whole event. It has 28 tools against 189, 58 slash commands against 91, 23 skills against 55, and the same 6 agents. This follows R1 and is enough for `test_the_probe_keeps_only_built_ins`.

## Notes

**End-to-end path.** I ran `sdlc.py harness` bare in a scratch git repo.
- It exited 0 and wrote `.sdlc/reports/harness-2026-12-18.json`.
- The file holds `schema: 1`, `claude: 2.1.352`, 19 `cli` entries, 70 `flags`, 14 `plugins` and `session: null`, and `why` is empty.
- `git status --porcelain` printed nothing, so the snapshot leaves the checkout clean.

**Tests I ran.**
- `tests/test_harness.py` passed 12 of 12.
- The harness, overlap, wrap, evaluate, unmeasured and marker tests in `tests/test_retro.py` and `tests/test_feature_map.py` passed 18 of 18.
- The gate record `build/round-1.gate.md` shows PASS from `./check.sh`. I did not rerun it.

**Directed changes.**
- R1: the fixture matches the capture's agents and its version, 2.1.351.
- R2: `Evaluates` is in `BODY_KEYS` at `scripts/sdlc.py:204`.

**What I couldn't run.** A hook refused `sdlc.py retro` as a step of `/sdlc:retro`. Its message was: "`sdlc.py retro` is a step of /sdlc:retro, a skill only the person starts." I did not try again. The `retro | jq .harness` and `retro --report` checks rest on the retro tests that passed.

**`checks.md`: read, not run.** I expect all four to exit 0, because the changed files are in the worktree: `skills/retro/SKILL.md`, `guide/process.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`. I did not grep their exact phrases, so these are expectations, not confirmations.
- *Retro reads the snapshot*: the skill carries the `harness` part, the `Evaluates:` line, "never a swap" and the Step 7 nudge, and the frontmatter does not mention `harness`.
- *The stance is in the guide*: the guide has the stance paragraph.
- *The docs name harness*: the reference and the feature map carry the new text.
- *The first overlaps are marked*: the feature-map markers match R18's list.

## Evidence

```
$ S=$(mktemp -d) && git init -q $S && cd $S && git commit -q --allow-empty -m i && W=<path-to-clone>/.claude/worktrees/431-harness-snapshot-and-built-ins-evaluated-before-adopted && uv run --quiet --script $W/scripts/sdlc.py harness; echo exit $?; ls .sdlc/reports; git status --porcelain; python3 -c "
import json,glob;d=json.load(open(glob.glob('.sdlc/reports/harness-*.json')[0]));print({k:(v if not isinstance(v,list) else len(v)) for k,v in d.items()})"; echo $S
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_harness.py
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_retro.py tests/test_feature_map.py -k "harness or snapshot or overlap or wrap or evaluat or unmeasured or marker"
```
