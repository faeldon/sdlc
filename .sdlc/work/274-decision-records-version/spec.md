---
id: 274
slug: decision-records-version
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 274 — A decision approving an artifact records the version approved · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

1. R1. `read_ledger()` (`factory.py`) gives every line it reads a `version` key. On a line the person decided (`decided_by == "person"`), it is the single token with no spaces after the last ` @ ` at the end of the answer (`→ decided: approved @ fig-v12` gives `fig-v12`). Otherwise it is None: an answer with no ` @ <token>` at its end, a line autopilot answered, a settled, superseded or open line, and a look. `answer` stays the whole text after `→ decided: `, version included. `test_a_decided_line_carries_the_version_approved` (`tests/test_factory_decisions.py`) fails if any of these cases reads otherwise.
2. R2. A versioned line reads as it does today for every reader that doesn't know about versions. `LEDGER_RE` still matches it. `read_ledger()`'s other keys (`decided`, `open`, `answer`, `decided_by`, `settled`, `superseded_by`, `options`, `why`) are the same as on an unversioned line with the same answer text. `scripts/factory_records.py`'s readers (`open_ledger()`, `confirmed_defaults()` and the run reading that collects `pending`/`assumed`/`looks`) return what they return today. An answer starting `upgrade to Tier 2` or `move R<n> to Verification` still matches `UPGRADE_ANSWER_RE` and `MOVE_ANSWER_RE` with ` @ <version>` after it. `test_a_versioned_line_reads_as_today_for_every_reader` fails if any of them differs.
3. R3. `cmd_ask()` treats a default as kept by the words before its version: `→ decided: the assumed default, confirmed @ v3` is kept (`KEPT_ANSWER`). So `next` is not `rebuild` on that ground, and `unbuilt_defaults()` is still applied to it. `test_a_kept_default_with_a_version_is_still_kept` fails if it reads as a changed answer.
4. R4. `agent --task decided --decision D<n>` on a line with a version gives the builder a prompt that names the version and asks for `- VERSION: D<n>: <the version built from>` in its report. This is `decided.md`'s new `version` part, after `main`. A line with no version gets today's prompt, unchanged. `test_a_decided_version_reaches_the_builders_prompt` (`tests/test_prompts.py`) fails if the version or the `- VERSION:` request is missing, or if an unversioned line's prompt changes.
5. R5. Every builder prompt (`build`, a restart's `build`, an upgraded `build`, `fix`, `rework`, `decided`) in a run whose ledger holds at least one line the person decided with a version also gets `common.md`'s new `versions` part. That part lists each one as `D<n> @ <version>`, in id order, and asks for a `- VERSION:` line for each. A ledger with none sends exactly today's prompt. No reviewer's, arbiter's or approver's prompt gets this part. `test_every_builder_prompt_names_the_approved_versions` and `test_a_ledger_with_no_version_sends_todays_prompt` fail otherwise.
6. R6. `version_mismatches(folder, rnd)` lists, for each line the person decided with a version, the newest `- VERSION: D<n>: <text>` line outside a code fence (`unfenced_lines()`) in builder reports `build/round-<R>.md` with R ≤ `rnd`. It reports a mismatch when no such line exists ("names none"), or when its text, trimmed, isn't exactly the approved version. Each mismatch has the id, the approved version, and what the report names, with its round. `test_a_report_naming_another_version_is_a_mismatch` covers four cases: another version (mismatch), none (mismatch), the same version (none), and a `- VERSION:` line only inside a fence (mismatch, names none). It fails if any reads otherwise.
7. R7. In a review round where `version_mismatches()` finds any, exactly one reviewer's prompt gets `review.md`'s new `versions` part. That reviewer is `code` when it is among the round's expected reviewers; otherwise it is the first of them in `REVIEWERS` order. The part names each mismatch and asks for a `- CHANGE:` for each: build from the approved version and name it on a `- VERSION:` line. A round with no mismatch sends today's review prompts. `test_a_version_mismatch_reaches_one_reviewer_as_a_change` fails on a mismatch with no reviewer told, more than one told, or a prompt changed with none. This is the part of the intent's second test that runs unattended; the CHANGE the agent then writes is checked under Verification.
8. R8. `PROMPT_PARTS` declares `decided`'s `version` (`decided version`), `common`'s `versions` (`versions`) and `review`'s `versions` (`mismatches`), and the three prompt files hold them. `_prompt_file()`, through the existing prompt-file test in `tests/test_prompts.py`, fails on a part declared and missing, or present and undeclared.
9. R9. The words that ask for and read the version are where each actor reads them:
   - `agents/builder.md` says a line decided ` @ <version>` is built from that version and reported on `- VERSION: D<n>: <version>`.
   - `agents/reviewer-code.md` says a version mismatch the prompt names is a `- CHANGE:`.
   - `skills/decide/SKILL.md` asks the version for an item approving an artifact kept outside the repo and records it as ` @ <version>`.
   - `skills/build/SKILL.md` records a version the person gives the same way.
   - `plugins/factory/README.md`'s ledger paragraph shows the form.

   `test_the_version_line_is_named_where_it_is_read` (`tests/test_factory_decisions.py`) fails if any of these five files lacks its line. `tests/test_skills.py` still passes on both skills (one WAIT each, `allowed-tools` unchanged).

## Design

**The form.** A decided line can end ` @ <version>`, where the version is one token with no spaces:

```
- [x] D3 (builder round 2, blocking): Approve the board layout before I wire it? → decided: approved @ fig-v12
```

A new `VERSION_RE = re.compile(r"^(.*\S) @ (\S+)$")` in `factory.py` sits beside `DECIDED`. A helper, `answer_version(answer) -> tuple[str, str | None]`, returns the words and the version, or the whole answer and None. It is the one place the form is parsed. What a version is (a design tool's version id, a doc's revision, a commit, a date) stays the host's. The plugin carries the text and compares it as text, trimmed, never normalised.

**Reading it (R1–R3).** `read_ledger()` adds `version`, from `answer_version(answer)[1]` only when `decided_by == "person"`. Autopilot's answers are the default's option text, never something the person gave, so they carry none, whatever their text. `answer` keeps the full text, so the board, ship's ledger view and `decide`'s autopilot list keep showing what the person wrote. In `cmd_ask()`, the two `== KEPT_ANSWER` / `!= KEPT_ANSWER` comparisons compare `answer_version(answer)[0]`. Those are the only exact-match readers of a person's answer that a version can reach:

- `LOOK_SEEN` is never asked for a version.
- `CONFIRMED` is written only by the landing.
- `UPGRADE_ANSWER_RE` and `MOVE_ANSWER_RE` match by prefix.

`scripts/factory_records.py` is not touched. Its readers match the line with `LEDGER_RE` and partition on `DECIDED`, and a trailing ` @ <version>` is part of group 5 and of the answer, as any other text is.

**Handing it to the builder (R4, R5).** In `_task_prompt()`'s `decided` branch, once `entry` is found, `entry["version"]` (when set) appends `prompt_part("decided", "version", decided=…, version=…)`. One helper, `approved_versions(folder)`, gives `"D3 @ fig-v12; D5 @ r41"` from `read_ledger()`, or "" with none. Every builder task appends `prompt_part("common", "versions", versions=…)` when that string is non-empty. The builder's tasks are already one set (`TASK_ROLES` maps them to `builder`), so the branch is on the role, not on a list of tasks. A `decided` prompt gets both parts: `version` names the line just answered, and `versions` names the whole set, which a builder needs on the rounds after it.

**Comparing it (R6, R7).** `version_mismatches(folder, rnd)` reads the builder reports `build/round-<R>.md` for R ≤ `rnd` through `unfenced_lines()`, as `unbuilt_defaults()` does for `- BUILT:`. It keeps the newest `- VERSION: D<n>:` line per id (`VERSION_LINE_RE = re.compile(r"^\s*- VERSION:\s*(D\d+):\s*(.+?)\s*$")`). It compares that with each approved version. In `_task_prompt()`'s `review` branch, after the existing parts, the round's expected reviewers (the `verdicts` reading's `reviewers`) choose the one that is told: `code` if present, else the first in `REVIEWERS` order. That reviewer gets `prompt_part("review", "versions", mismatches=…)`, worded as `D3: approved @ fig-v12, round 2's report names fig-v10`, or `… names none`. Other roles get nothing new.

Why the script compares and a reviewer flags: the comparison is text against text, so it belongs to the script, where a test pins it. Whether it calls for rework is a finding, and findings go through the review, the arbiter and the builder's rework like any other. One reviewer is told, so the arbiter gets one CHANGE, not one from each reviewer. `code` runs at both depths by default (`[light] reviewers = ["code"]`). The fallback covers a host whose `[light]` names others.

**Where the version comes from.** The person types it. In `decide` Step 1, when an item asks the person to approve something kept outside the repo (a design, a board, a document), the question also asks which version they approved, as text. Step 3 writes the answer as `<answer> @ <version>`. An answer the person types already ending ` @ <token>` is written as typed. `build`'s supervisor records a version given in its blocking dialog the same way. Neither skill makes up a version, offers one, or reads one from anywhere. Both skills keep their single WAIT and their `allowed-tools` (`Edit` already writes the line). The WAIT's preview shows the answer with its version, so the yes approves the version too.

**Edge cases.**

- A typed answer that happens to end ` @ <word>` (`ask me @ standup`) is read as versioned. The cost is one `- VERSION:` request to the builder and, without a matching line, one CHANGE the arbiter can drop. That is documented in `decide`.
- A version with spaces can't be recorded; the skill asks for a single token.
- A versioned line decided at `stage: test`, then sent back with `/sdlc-factory:build`, reaches the restart's builder through R5.
- A change shipped by hand runs no factory review. Ship's ledger view shows the version in the answer.

### Boundaries

- **Always:** a version written in `decisions.md` is shown wherever its answer is, and reaches every builder prompt of the run. A mismatch reaches exactly one reviewer.
- **Ask first:** nothing new. The version is part of the answer the existing WAITs approve.
- **Never:** the plugin doesn't fetch, guess, offer or normalise a version. It never adds a version to autopilot's answer. It never stops a run, ejects or escalates on a mismatch by itself. It doesn't change `factory_records.py`'s copies or the ledger's line regex.

## Contracts touched

- **Core's copies of a run's records live in `scripts/factory_records.py`, pinned by tests.** The ledger's line shape (`LEDGER_RE`, `DECIDED`) is unchanged. ` @ <version>` sits inside the answer text those copies already read as a whole, so no copy changes and no pin moves (R2 checks this).
- **Every prompt is text in the plugin's `prompts/`, and `PROMPT_PARTS` is what each must hold.** The three new parts are declared there, and `_prompt_file()` still refuses a file that differs (R8). Free text from the person reaches a session only through a file the script reads, never a shell argument. The version is read from `decisions.md`, as the answer already is.
- **Agents that judge have no Write.** The reviewer raises a `- CHANGE:` in its reply, as today, and only the builder edits. No agent's tools change.
- **A writing skill has exactly one WAIT, and its yes options preview what the yes writes.** `decide` and `build` keep theirs. The preview already shows each answer, which now includes its version. No new command, so no new `Bash(...)` rule.
- **Autopilot's calls are always its own.** A `→ decided by autopilot:` line never carries a version (R1), so autopilot can't approve a version for the person.
- **Mechanism vs. policy.** What a version is, and how a build learns which one it used, stays the host's. The plugin carries and compares text only.
- **`decide` answers nothing itself.** It asks for the version and records the person's words. It never fills one in.

No invariant needs to change.

## Alternatives rejected

- **A separate ledger line for the version** (an indented `- VERSION:` under the decided line, like `- OPTION:`). `decide` and `build` edit "that line alone", and `sub_lines()` stops at the first line that isn't an option or a why. One edit carrying both the answer and its version keeps the two from drifting apart.
- **Stripping the version out of `answer`.** The board, ship's ledger view and `decide`'s list all show `answer`, and would stop showing which version was approved, which is the gap the intent is about.
- **Offering the version from the artifact's own record.** The plugin knows nothing about a host's design tool or document store. Reading one would mean a host command or a tracker-like adapter per tool, and the intent keeps what a version is as the host's.
- **The script stopping the run on a mismatch** (a `verdicts` problem, a mend, or an escalation). A mismatch is a build that went to the wrong input, which the builder can fix. The review, arbiter and rework loop is the path for that, and a stop would hand the person a rework the factory can do.
- **The behaviour reviewer or the approver comparing.** The behaviour check runs the change and has nothing that tells it which artifact version the code follows. The approver runs once, after the rounds, when only escalation is left, though it already escalates "a decided one the build doesn't follow" if one slips through.
- **Telling every reviewer.** That gives up to seven identical CHANGEs for the arbiter to merge, and noise in every reply.
- **Parsing the version in `factory_records.py` too.** No core reader needs it. Adding it would mean a new pinned copy for nothing.

## Verification

- `uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_prompts.py tests/test_skills.py -n auto`: all pass, including the tests R1–R9 name.
- `./check.sh`: ruff, format check, the full suite and `claude plugin validate --strict` all green.
- For the person: `sdlc.py run-cases` for the `decide` and `build` cases (paid). They pass, and a `decide` case approving an artifact records `→ decided: … @ <version>`.
- For the person: one factory run on a scratch change where `decide` records `approved @ v2` and the builder's report says `- VERSION: D1: v1`. The code reviewer's `reviews/round-<n>/code.md` holds a `- CHANGE:` naming the mismatch, the arbiter keeps it, and the rework's report says `- VERSION: D1: v2`. This is a paid run, so it is the person's.

