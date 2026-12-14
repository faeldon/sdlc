I built all ten requirements. The live capture settled the open question: on Claude Code 2.1.346, Bash permission rules match the agent's own command, not the wrapper. So a host's Bash `allow`, `deny` and `ask` rules no longer force the whole-session hold. Only a settings file whose rules can't be read still does, and that includes this repo's own `.claude/settings.json`, which now keeps per-command holds. Everything is left uncommitted.

**The capture (R1):** I made the one paid run, two nested `claude -p` sessions on 2.1.346: one in `default` mode, one in `bypassPermissions`. A script built `tests/fixtures/shell-prefix/permissions.json` from the sessions' own output and the prefix's log.
- In `default`, only the allowed command ran; the denied, asked and plain ones were refused.
- In `bypassPermissions`, the denied and asked commands were refused, and the allowed and plain ones ran.
- The spec's `echo` commands didn't work: `echo` runs without asking under `default`, so that first run couldn't test the allow rule. The recipe uses `touch` instead, and the fixture's `how` says why. Even that first run showed the deny rule matching the model's command while the wrapper's script started with `source …`.
- The raw logs are in `/tmp/sdlc376`.

**Slices** (in `plugins/factory/scripts/factory.py` and `tests/test_machine.py`):
1. **R1–R3:** `rules_finding()` reads a capture into `"command"`, `"wrapper"` or none. `RULES_MATCH = "command"` and `RULES_MATCH_FROM = (2, 1, 346)` record the finding. New tests: `test_the_permission_capture_is_well_formed`, `test_a_capture_gives_its_finding` (6 cases), `test_the_finding_is_the_captures`. All three were red before the code (7 of the 8 cases failed).
2. **R4:** `bash_rules()` now returns each named file with its kinds: `allow`, `deny`, `ask`, `allow-narrow` (an allow other than the bare `Bash`) or `unknown`. `test_a_settings_file_is_read_for_bash_rules` checks the kinds for the 12 old cases plus 4 new ones. `test_every_settings_source_is_read_for_bash_rules` reads the new shape.
3. **R5–R9:** a new `rules_fall_back()` decides which files force the fallback. `command_slots()` now checks the version before judging the rules.
   - New tests `test_rules_matching_the_command_keep_holds`, `test_rules_matching_the_wrapper_fall_back_only_where_they_could_change` and `test_this_repos_own_rules_hold_per_command` were red in the 12 cases where holds should now stay on.
   - The three Bash-rule fallback cases and the main-checkout test now run twice: once with no finding, once with `RULES_MATCH_FROM` just above the running version. They had to be restructured because under the `"command"` finding those rules no longer fall back.
   - The R9 cases are unchanged and still pass.
4. **R10:** the code comment, both docstrings, the factory README's *Per-command slots* and REFERENCE's *The machine's share* now carry the same sentence about the finding and its version. The old opposite claim is gone. `checks.md` has `## The docs state the recorded finding`.

**Tests run:**
- `tests/test_machine.py`: 373 passed.
- `test_nothing_local`, `test_modules` and `test_windows`: 407 passed.
- ruff check and format check: clean.
- The `checks.md` block, run from a copy: exit 0.

**`plan.md`:** written before the code, after the capture. It records the finding and the switch from `echo` to `touch`.

**`notes.md`:** one open item. The risk the spec flagged still stands: a later `claude` that matched rules against the wrapper would quietly stop a host's `deny` rules from binding until someone reruns the capture. Also noted: an `ask` rule is refused under `bypassPermissions`, and `--permission-mode default` is accepted even though `--help` lists `manual`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -p no:xdist tests/test_machine.py
$ uv run --group dev pytest -q -p no:xdist tests/test_nothing_local.py tests/test_modules.py tests/test_windows.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py
$ sh /tmp/sdlc376/check.sh

I haven't built your direction: it contradicts spec R5, so I need you to choose which one holds. Nothing changed this round; the round-1 build is still in place and passing.

There's an id clash to keep straight: your direction is filed as "R1" in `decisions.md`, while the spec also has an R1 (the capture). Below, "R1" means your direction and "R5" means the spec's requirement.

**The conflict.** R5 says that when rules match the agent's command (which the capture showed on Claude Code 2.1.346), a Bash rule of any kind keeps per-command holds on. Its check, `test_rules_matching_the_command_keep_holds`, covers `allow`, `deny`, `ask` and unreadable files. Your direction says `deny` and `ask` rules fall back whatever the finding. On `deny` and `ask` the two give opposite answers, so I'm not building either over the other or editing `spec.md`.

**What changes if you choose your direction.** The change is small:
- `rules_fall_back()` falls back on a `deny` or `ask` rule under every finding.
- R5's test expects a fallback for `deny` and `ask`.
- The sentence in the README and REFERENCE saying a host's `deny` and `ask` rules keep holds per command is reworded.

The R6 cases (rules matching the wrapper) already treat `deny` and `ask` this way. This repo's own `.claude/settings.json` holds only `allow` rules, so R8's outcome is unaffected. Your direction would also cover the risk in `notes.md`: a later `claude` that matched rules against the wrapper could no longer quietly stop a `deny` rule from binding.

- DECISION: [blocking] Follow the direction R1 (deny and ask rules fall back whatever the finding; only allow rules are lifted) over spec R5 (any Bash rule keeps holds on under the `command` finding)? Recommend following R1 over R5.
  - OPTION: follow R1 over R5 — `deny` and `ask` keep binding even if a later `claude` changes how it matches; a host with a `deny` or `ask` Bash rule keeps the whole-session hold
  - OPTION: keep R5 — such hosts also get per-command holds; a later matcher change could unbind their `deny` rules until someone reruns the capture
  - WHY: it is the safer of the two for a host's `deny` rules, and only a few hosts lose per-command holds, since `/sdlc:setup` writes only `allow` rules

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -p no:xdist tests/test_machine.py -k "keep_holds or could_change or own_rules or fall_back_to_the_whole or main_checkouts or read_for_bash_rules"

I built D1: a Bash `deny` or `ask` rule now keeps the whole-session hold whatever the finding, and only `allow` rules get per-command holds. `tests/test_machine.py` passes in full (375 tests), ruff is clean, and the `checks.md` block exits 0.

**Test first.** I rewrote `test_rules_matching_the_command_keep_holds` for D1 and widened it to also cover a bare `Bash` allow rule (5 kinds in each of 2 modes, 10 cases). It failed in the 4 `deny`/`ask` cases until the code change, then passed.

**Code** (`plugins/factory/scripts/factory.py`):
- `rules_fall_back()` now falls back for any file with an `unknown`, `deny` or `ask` kind, whatever the finding. A narrow `allow` rule falls back only when rules match the wrapper and the mode is `auto`.
- Its docstring, the comment above `RULES_MATCH` and `command_slots()`'s docstring now state this, citing D1.
- The wrapper-finding test (R6) and the test on this repo's own rules (R8) needed no change. Under the wrapper finding `deny` and `ask` already fell back, and this repo's settings hold only `allow` rules.

**Docs:** the factory README's *Per-command slots* and REFERENCE's *The machine's share* now say that only Bash `allow` rules keep holds per command. Both list `deny`/`ask` rules among the cases that still hold the session whole. I also rewrapped the round-1 lines there that had gone past 100 characters.

**`checks.md`:** the R10 check now also greps both docs for the `deny`/`ask` wording.

**`plan.md`:** records D1 on `rules_fall_back()` and on R5's test.

**`notes.md`:** I narrowed the drift item. Since D1, a later `claude` that matched rules against the wrapper can't unbind a `deny` rule. It could still make a narrow `allow` rule stop matching under `auto`, which would send the call to the classifier.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -p no:xdist tests/test_machine.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py
$ sh /tmp/sdlc376/check.sh
