I've cut the retro skill from 48,282 bytes to 33,332 (14,950 smaller, about 3,700 tokens at `prose`'s bytes ÷ 4), and every rule about reading a figure is still in it, said once. The full gate passed, and the work is uncommitted for you to review.

## What changed

- **Step 0** no longer lists the output's fields. It says where to look instead: the top-level names, the Step 2 pass that reads each figure, and `docs/REFERENCE.md`, *Retrospectives*. Then it gives the five rules that hold everywhere (null is never zero, `unknown` is neither good nor bad, read a figure with its `n`, check `process.underneath.changed` before any trend, report `problems`). Last come three short "what a name doesn't say" lines: `report`, `follow_through`'s `same_title`, and `tests.failures`, which no pass reads.
- **Every other rule** now sits in the Step 2 pass that uses the figure, unless it was already there. The table below maps each old bullet.
- **Untouched:** no script or template changed, so `sdlc.py retro` prints what it did before. Steps 4 to 7, the question and the out-of-scope list are as they were. Nothing moved into a side file.
- **`docs/REFERENCE.md`** gained the facts it lacked:
  - what a null `since` means
  - the `changes` row fields
  - `process`'s `cycle`, `time`, `agent_share`, `wip` and `capacity`, and their resting on `measured`
  - `report`
  - `metrics.uncaptured` and `metrics.in_change`
  - a hotspot's null `lines` and `gone`
  - `prose`'s `bytes` and `est_tokens`
  - `product.uncited`'s three `why` values, and `none_themes`' `recurring` and `(no theme)`
  - `hosts.read.unlisted` and `hosts.busiest`

## Tests

- **`test_retro_s_skill_stays_under_its_budget`** (new): caps the skill at 33,500 bytes (the size rounded up to the next 500, under the 37,500 ceiling). I added it to the fast `--static` set, since CONTRIBUTING.md says that set holds the skills' budgets.
- **`test_retro_s_readings_are_each_said_once`** (new): checks that each of the 29 rules occurs exactly once in the skill. The `$0` rule had no test before this.
- **Nine tests** used to check that field names appeared in Step 0. Each now checks the rule where it lives, usually with a stronger phrase than before:

| Test | Now checks |
|---|---|
| `…names_the_coverage_fields` | `serves` and the three `uncited` `why` values in the passes |
| `…points_at_the_survey_when_tests_are_due` | `tests.failures` in Step 0; the `tests.due`, `tests.times.state` and `set retro.test_times` lines in Step 7 |
| `test_retro_skill_reads_origins` | "never read as `self`" in the direction pass |
| `…cites_the_report…` | `report` in Step 0 |
| `…reads_the_last_rating` | Step 0 part dropped: the direction pass was already checked for `experience` and its hint rule |
| `…closes_its_own_loop…` | `direction.items`, `next_ids`, `vanished` and the `dropped` rule in the direction pass |
| `…name_the_numbers` | `uncaptured`, "upper bounds" and "never the follow-up `rework`" in the process pass |
| `…process_pass_reads_workarounds` | `scorecard` and "under five changes either side" in Step 0 |
| `test_skills_read_host_specifics_from_config[sdlc:retro]` | unchanged; `retro.evidence` is now named in the product pass |

The `…name_the_numbers` test used to slice the process pass on `4. **Direction.**`, a heading that doesn't exist, so it was searching the rest of the file. It now stops at `4. **Product**`.

## Broken runs

- **Skill shrinks and stays small:** I padded Step 0 by about 200 bytes and the budget test failed ("33528 bytes", over 33,500). I removed the padding and it passed.
- **Each rule survives, once:** removing "never $0" failed the new test (count 0), and saying the `rework_questions` line twice failed it too (count 2). Removing "never read as `self`", the `in_change` clause, the `uncited` `why` values, the `scorecard` trend sentence and the `tests.failures` line made the five matching moved tests fail on their assertions. Everything was put back with Edit and the file is back to 33,332 bytes, green.
- **`sdlc.py retro` prints what it did before, and Steps 4 to 7 keep their words:** both are acceptance checks in `checks.md`. Neither needed a broken run.
- **REFERENCE.md holds the cut facts:** prose, shown by the table below and checked by review.

## Old Step 0 bullets, kept or cut

| Old bullet | Kept, and where | Cut, and where else it's said |
|---|---|---|
| `since` | — | null means the whole history: REFERENCE (added) |
| `changes` | null `release` means users haven't had it: product pass (already there) | fields: REFERENCE (added) |
| `rework` / `rework_questions` | "only as someone declared it", "questions, never counted as rework": process pass | `via`, `dropped`: REFERENCE |
| `open`, `ideas`, `tiers`, `impacts`, `releases` | — | the names |
| `origins` | `unknown` "never read as `self`": direction pass | kinds: REFERENCE |
| `hosts` | never name one, and `setup_recorded` is never the running version: direction pass | `read.*`, `window`, `all`: REFERENCE; `unlisted` and `busiest` added |
| `harness` | a wrap is never proposed for adoption, since `elsewhere` is unmeasured: direction pass (already there) | kinds, `overlaps`: REFERENCE |
| `process` | timed views rest on `measured` (the null rule in Step 0); `report`: Step 0 | views: REFERENCE (added) |
| `by_way` | a hand-built change's dollars are missing, never $0: direction pass, beside `by_way` | fields: REFERENCE |
| `scorecard` | trend `unknown` without `last` or under five changes either side; small `n` is a hint: Step 0 | rows: REFERENCE |
| `work_mix`, `time_to_users`, `follow_through` | aimed right; `same_title` is a question, never a count: Step 0 | classes, medians: REFERENCE |
| `experience` | a hint, never a finding: direction pass (already there) | REFERENCE, *Experience* |
| `entries` | leaves out nits and entries being built: direction pass (already there) | REFERENCE |
| `nits` | the threshold reading: process pass (already there) | `age_days`: the name |
| `bugs` | `on_paths`, `unknown` or null `names`, `unattributed` (already there); `unknown_details` lower bounds, `by_approval` never folded, `not_yet` not judged: process pass | rest: REFERENCE |
| `unmeasured` | the process pass reads it (already there) | — |
| `simplicity.workarounds` | the process pass (already there) | fields: REFERENCE |
| `simplicity.subtraction` | "never as proof that it caused them": process pass (already there) | fields: REFERENCE |
| Trust (`coverage`, `greyed`, `underneath`) | Step 0's general rules | REFERENCE |
| `prose` | Step 1 and the cost pass (already there) | `est_tokens`: REFERENCE (added) |
| `architecture` | null `lines` with or without `gone`; `host` rows mean what the host says; the 30-change lookback: architecture pass | `kinds`, `rows`/`not_rows`: REFERENCE |
| `spend` | `unrecorded` is in no call or word figure: process pass | fields: REFERENCE |
| `tests` | `failures` undercounts, and no test is called useless: Step 0 | `times`, `drifted`, `due`: REFERENCE; Step 7's lines |
| `questions` | — | REFERENCE (shown under `## Questions`) |
| `direction` / `milestones` | `vanished` vs `dropped`: direction pass (already there) | `next_ids`, first retrospective: REFERENCE |
| `metrics` | stops are upper bounds; the `extra` kinds; `uncaptured` not guessed; dispositions only over `answered`; `in_change` is not the follow-up `rework`: process pass | `prompts` `recorded`: REFERENCE, *Metrics* |
| `product` | the three `uncited` `why` values; `evidence` passed through unread: product pass | `none_themes` `recurring`: REFERENCE (added) |
| `problems` | reported, never guessed around: Step 0 | — |

## Evidence

- `pytest tests/test_skills.py::test_retro_s_skill_stays_under_its_budget` before any cut: 1 failed.
- `pytest -n 4 tests/test_skills.py tests/test_findings.py tests/test_retro.py` after the cut: 9 failed and 641 passed on a `-k` filter. After moving the assertions, on all three files: 1 failed and 1,322 passed. After fixing that one, the survey test passed.
- The broken runs above, each by name: red on its assertion, then 6 passed and 2 passed once restored.
- `pytest --static`: 9 passed. `pytest tests/test_impact_gate.py tests/test_round_gate.py`: 113 passed.
- Both acceptance checks passed by hand with `SDLC_BASE` set, and `sdlc.py accept 818` gave `"passed": true`.
- `factory.py check 818`: the full gate ran to "✔ Validation passed" and is recorded as green. The second run ran nothing.
- `git grep` of README.md, docs/ and AGENTS.md for "budget" and for anything restating the Step 0 list: only CONTRIBUTING.md's description of `--static`, which is why retro's budget test went into `STATIC`.

`notes.md` has one open line: the survey's budget test isn't in `STATIC` either, though CONTRIBUTING.md says that set holds the skills' budgets. I left it alone as outside this change.

- UNTESTABLE: none

I wrote no SKIP REVIEW line: the diff rewrites prose the skill follows, so the behaviour review may be needed.
