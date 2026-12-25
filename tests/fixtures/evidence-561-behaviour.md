VERDICT: CHANGES

- CHANGE: skills/setup/tune.md:53: the seed template runs the body placeholder into the Theme line (`...a word and a colon.>Theme: <a word ...>`). A seed drafted from it puts `Theme:` at the end of the body's last line, and the `Theme:` line then isn't a line of its own. `/sdlc:idea`'s entry shape, `skills/idea/SKILL.md:120-128`, has it on its own line, and the register reads it as a line. Put a newline before `Theme:`.

I'm sending this as a CHANGE, not a finding. I didn't run `inbox-commit` on a drafted seed (that would write), so the effect on `entry_problems()` is unconfirmed.

## Notes

The end-to-end path, `sdlc.py tune` against this repo's history, does what the spec says:
- **Exit and shape:** it exits 0 and prints JSON with `window`, `keys` and `overall`.
- **Window (R7):** it covers 30 of 30 changes, 29 built by the factory and 1 by hand.
- **Keys (R1):** 56 keys, each listed once.
- **Rows (R2):** all 28 rows are either measured (`n` above 0, with `of`) or unmeasured (`value` null, `n` 0, with a reason). None is malformed.
- **Flags (R10):** `guards_review` is set on 13 keys. No `note` appeared, which fits this repo: `land_rest` is presumably unset along with `round_check`, and I didn't check that.
- **Unmeasured figures (R5):** the builder's own check seconds and ship's own check seconds are unmeasured with reasons.
- **Hand gate (R4):** its seconds and waits are unmeasured with reasons, which fits the one by-hand change recording no `Waited:` line.
- **Tests:** `tests/test_tune.py` passes, 13 tests. That is the named test file, not the suite.
- **Gate:** I didn't rerun it. `build/round-1.gate.md` records PASS for `./check.sh --round`, with scope `round`.
- **Skill wiring (R12, R17, R18):** `SKILL.md` names `tune.md` at Step 0, has a `tune` Bash rule and `tune` in its argument hint, and does the seeds before the config in Step 5. `tune.md` is 69 lines, under the 70 limit.

I read each section of `checks.md` against `tune.md`, `SKILL.md` and the docs. I did not run any of them.
- **The prompt names its goal and three outlets:** I expect a pass. `tune.md` has all six phrases.
- **A key never lands ahead of its code:** I expect a pass. Both phrases are in `tune.md`.
- **A lighter review is shown as one:** I expect a pass. `tune.md` has the `lightens review:` text and "here and in the question's preview".
- **Nothing to change writes nothing:** I expect a pass. "With nothing worth changing, say so and stop" and "ask nothing and write nothing" are both there.
- **Seeds are filed before the config is written:** I expect a pass. "Seeds first, while nothing else is uncommitted" is in `tune.md`, and the Step 5 text "they are committed before the config is written" is in `SKILL.md`.
- **The docs name tune:** I expect a pass. The working tree shows `docs/REFERENCE.md`, `docs/FEATURES.md`, `docs/PROCESS.md`, `README.md`, `docs/CONTRIBUTING.md` and `AGENTS.md` all modified. I did not grep their exact strings.

## Evidence

- `$ uv run --quiet --script scripts/sdlc.py tune > /tmp/tune561.json` — exit 0, 31768 bytes of JSON.
- `$ python3 -I - (reads /tmp/tune561.json)` — 28 rows, 0 malformed. 56 keys, 56 distinct. 13 keys with `guards_review`.
- `$ uv run --group dev pytest tests/test_tune.py -q -n 2` — 13 passed.
- `$ uv run --quiet --script scripts/sdlc.py setup-commit --help` — usage printed, so the command exists.
- `$ git status --short` — shows the modified docs, settings, `scripts/retro.py` and `skills/setup` files.
- `$ grep -n "colon" skills/setup/tune.md | cat -A` — shows the `colon.>Theme:` run-on at line 53.
- `$ sed -n 112,132p skills/idea/SKILL.md` — shows `Theme:` on its own line in the register's entry shape.
