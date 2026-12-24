---
id: 546
slug: major-release-is-the-persons-decision
kind: spec
created: 2026-12-24
updated: 2026-12-24
---

# 546 — A major release is the person's decision, never added up from changes · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-23-18, 2026-12-23-20

**The impact and its old name**

R1. A change's impact is one of `breaking`, `minor`, `patch` or `none`, in that order, in both
`sdlc.py`'s `IMPACTS` and `factory.py`'s copy. `tests/test_train.py`'s pin fails if the two differ,
and `tests/test_feature_map.py` fails without an `impact: breaking` entry in `docs/FEATURES.md`.

R2. A closed change whose committed `intent.md` says `impact: major` is read as `breaking`
wherever history is read: `unreleased`'s and `release --check`'s changes, the release notes,
`retro`'s `impacts` count, its work class (`capability`, by `impact: breaking`) and its growth
rows' `capability`, and the `impact` and `proposed` of a landing's `Sdlc-Landed` trailer. A test
closes a change with `impact: major` in a scratch repo and fails if any of these says `major`,
reports a problem, or counts it under `minor`.

R3. What an earlier version left in flight still works. Each of these reads as `breaking`, and a
test per case fails if it reads as anything else or stops the change:
an approver's `- IMPACT: major` line in `decision.md`; a person's `major` on a train already begun;
an `impact: major` signal in an autopilot run's saved state, which keeps its full `impact` weight;
and a shipped, unclosed change's `impact: major`, which `vet` doesn't report.

R4. `sdlc.py ship` refuses `impact: major` on a change not yet shipped, exits 1 and stamps nothing.
Its message names `breaking` as the value to write and says a major version is the person's to
name at release. A rerun on a change already at `stage: shipped` isn't refused for it. A test
covers both, and checks that the refused `intent.md` is byte for byte as it was.

R5. A synced issue whose change now reads `breaking` carries the label `impact: breaking` and loses
an `impact: major` label the plugin set before, while a host's own `impact: high` stays. A test in
`tests/test_archive.py` fails if both labels remain.

**The version**

R6. `next_version()` never returns a major bump. The highest impact among the changes decides, with
`breaking` counted as `minor`, `none` counted for nothing, and no special case below 1.0. The
parametrized test in `tests/test_release.py` fails unless `1.2.3` with a `breaking` change gives
`1.3.0`, `0.4.2` with one gives `0.5.0`, and `1.2.3` with a `patch` gives `1.2.4`. Another test
checks the same for one unit of a repo with `[[release.unit]]`.

R7. A major version is made only by `--version`. `release --version 1.0.0` from `0.x` and
`release --version 3.0.0` from `2.x` are accepted whatever the changes' impacts, and any other
`X.Y.Z` greater than the current version still is. A test fails if either is refused, or if a
version no greater than the current one is accepted.

R8. A `breaking` change alone makes a release due, and `release_due()`'s reason reads `breaking
change <ids>`. It also counts towards `release.due_after_changes`, as a `major` did. The tests in
`tests/test_release.py` fail otherwise.

R9. A retrospective is still due after a release that raises the major version, and not because of a
`breaking` change released in a minor one. `tests/test_retro.py`'s major-release tests pass
unchanged, and a new case fails if a `breaking` change in a minor release makes one due.

**The notes**

R10. With a `breaking` change in the batch, the notes open with a `**Breaking changes**` line and
those changes, oldest first, then an `**Other changes**` line and the rest, oldest first. Each
change keeps its one line, ending `(breaking)`, `(minor)`, `(patch)` or `(none)`. With only
`breaking` changes there is no second heading, and with none the notes are exactly as they are
today. A test compares the whole text in all three cases.

R11. The headings reach every place the notes go: the release commit's message, the annotated tag's
message, the changelog section and a release pull request's body. A test makes a release with a
`breaking` change and fails if `git tag -l --format=%(contents)` lacks the `**Breaking changes**`
line.

R12. Where a release goes through a pull request, a `breaking` change that landed after the
proposal and before the merge is listed under `**Breaking changes**` in the tag's notes, whether or
not the approved notes had that heading. Any other late change is listed after everything else, as
now. A test in `tests/test_release_pull_request.py` covers approved notes with and without the
heading, and fails if the heading appears twice.

**What the person sees before answering**

R13. `release --check` prints `next_major`: the direction doc's path and the full text of its `##
Next major release` section, as written, "None planned" included. It is `null` when the doc is
missing or unreadable, or the section is absent, empty or still the template's prompt. It never
adds a refusal, changes `next`, or changes the `approves` key of a release through a pull request.
A test covers each `null` case, a filled section, a repo with units and a repo that lands through
pull requests.

R14. `TEMPLATE_READS` names the `Next major release` heading for `direction.md`, so `drift` reports
a host's override of that template without the heading as `breaking`. A test in
`tests/test_setup_lifecycle.py` fails if it doesn't.

**The factory**

R15. The approver proposes `- IMPACT: <breaking|minor|patch|none>`. A `breaking` impact is the
landing's `impact: breaking` signal, so the batch isn't clear and `land --by auto` is refused,
whatever impact the person gave. `train --begin --impact <NNN>=breaking` is accepted, and `=major`
is refused with a message naming the four values. Autopilot weighs a `breaking` signal at the full
`impact` weight. The existing tests in `tests/test_land.py`, `tests/test_train.py` and
`tests/test_autopilot.py`, moved to the new value, fail otherwise.

**The docs**

R16. The process guide's *Which part to bump* and REFERENCE.md's *Releases* hold the new table and
rule, and the direction template's *Next major release* prompt says what makes a major release and
that a person decides it. In the guide and REFERENCE.md, `impact: major` appears only in the
sentence saying history's is read as `breaking`. Checked by a `checks.md` section, *The docs name
breaking*. `sdlc.py record` is rerun, and the gate's own drift test fails if it wasn't.

R17. No skill, agent prompt, README or map still offers `major` as an impact: `skills/ship`,
`skills/release`, `skills/status`, `skills/retro`, the factory's `skills/land`, `agents/approver.md`
and `README.md`, the root `README.md`, `docs/FEATURES.md` and `docs/PROCESS.md`. `skills/release`
says to show `next_major` beside the proposed version, and that a major is only the version the
person names. Checked by a `checks.md` section, *No skill offers major*.

**Nits**

R18. (2026-12-23-18) In a spec whose requirements are plain-numbered, `metrics.requirements()`
reads an indented line opening `R1.`, `R1)` or `R1:` with no list marker, after the first `<n>.`
item, as that item's own text. A test gives a three-item plain spec with such a line in its second
item, in each of the three shapes, and fails unless the result is `R1`, `R2`, `R3` with the line in
`R2`'s text. The existing cases, `  R3) Paren.` in a list of `R<n>` items among them, still pass.

R19. (2026-12-23-20) `status`'s `■ Bugs` count leaves out a bug that a shipped, unclosed change's
`fixes:` names, as *Next up* does. A bug named only by a dropped change still counts. A test in
`tests/test_bugs.py` covers both.

## Design

**One reading of the old name.** `scripts/run_records.py` gets the pair `major` → `breaking` and a
small function that returns the value an impact is read as, any other value unchanged. Both scripts
already load that module, so there is one copy. Its comment says it is a reading of history, kept
for good. It is used at each point where a recorded impact enters the code, and nowhere later:

| Where | What it reads |
|---|---|
| `_change_record()` | a landed or dropped change's `impact:`, so `unreleased`, the notes, `retro` and the late changes of a release all get `breaking` |
| `closed_changes()` | `impact` and `proposed` on the parsed `Sdlc-Landed` record |
| `load_change()` | an open or shipped folder's `impact:`, so `vet`, `status` and `sync` see `breaking` |
| `landing.read_impact()` | the approver's line. `IMPACT_RE` still matches `major` |
| `landing.persons_impact()` | the person's impact on a train already begun |
| `run_records.change_risk()` | an autopilot state's signal text, `impact: breaking` or `impact: major` |

`metrics.parse_trailers()` goes on returning what a trailer says, letter for letter. Only its
docstring changes, to say that a `major` there is from before `breaking`. After these points,
`retro.py`'s two tests for `("major", "minor")` become `("breaking", "minor")`.

**Ship.** `cmd_ship()` reads the raw `impact:` itself, not through `load_change()`, so it still sees
`major`. If the stage isn't `shipped`, it refuses with a message of its own, ahead of the general
one. Its refusals already come before the first write.

A host whose own process doc replaces the guide's *Which part to bump* may still tell its skill to
propose `major`. The refusal names the right value, and `drift` already reports the guide as changed.

**Tracker.** `_tracker_change()`'s `vocabulary["impact"]` becomes the four values plus `major`. The
vocabulary is the list of labels sync may remove, and nothing sets `major` any more, so the old
label comes off at the next sync.

**The version.** `BUMPS` becomes `("patch", "minor")`, and `next_version()` maps `breaking` to
`minor` before taking the highest. Both the major branch and the below-1.0 branch go. `bump` in the
JSON is then `minor` or `patch`, or `null` with `--version`, as now. `_plan_unit()`'s checks on
`--version` don't change. `closing._said_late()` calls `next_version()`, so a late `breaking` change
over a patch release still reads as higher than its bump.

**The notes.** `release_notes()` groups the lines, and its per-change line becomes a helper. The
headings are two constants beside it. They are bold text, not `###`, because `git tag -a -m` strips
lines starting with `#` from the message, and `gh release create --notes-from-tag` reads that
message. A second heading is needed because Markdown would otherwise join the two lists into one.
The changelog template and its `{{notes}}` placeholder don't change.

For R12, a second helper takes the approved notes and the late changes, splits the notes at the two
headings, adds each line to its group and renders them again. Notes with no heading are all "other"
lines. `_landed_late()` keeps recording one line per change, and `_notes_of()` calls the helper.

**The next major release.** `_release_plan()` adds `next_major` to its report, as `{"path", "text"}`
or `null`, once for the repo, not per unit. It uses `_direction_text()` and `_section()`, with a
decoding error read as no doc. It doesn't use `direction_open()`, which reads the register, and
release never does that. The pull request path takes its report from the same plan. The run that
only tags a merged release proposes no version, so it doesn't show it.

The release skill's Step 1 tells the model to show this text beside the current and next versions.
It is a fact, not advice: nothing compares it with the batch. The question's words and its answers
don't change, since `release as another version` is already one of them.

**A release or landing in flight during the update.** A release proposed as `3.0.0` by the old
arithmetic and not yet merged gets a new plan, so its key differs and `release --check` asks again.
One already merged is tagged with the notes the person approved, `(major)` included. If a change
landed late, it asks once more, since that change's recorded impact now reads `breaking`.

**The wording.** The table and paragraph for the guide and REFERENCE.md:

| `impact:` | The person holding the previous release… |
|---|---|
| `breaking` | has to change what they do: something renamed, removed or moved |
| `minor` | can do something new |
| `patch` | does the same things, working or described better |
| `none` | receives nothing different: tests, tooling, anything outside what is released |

> A release takes the highest impact among the changes since the last one, `none` counting for
> nothing and `breaking` as `minor`: a breaking change raises the minor version, and its line leads
> the notes under **Breaking changes**, so no one holding the last release misses it. The major
> version is never added up from changes. It is a person's decision, made with
> `/sdlc:release X.0.0`, for a release that changes what the product is to its users: a new
> direction, or a body of capability that changes how they use it, as the direction doc's *Next
> major release* plans it. 1.0.0 is one such decision. An `impact: major` in history, from before
> `breaking`, is read as `breaking` for good.

The guide holds the paragraph whole. REFERENCE.md holds the table, the rule in a sentence, and what
`release --check` prints. The guide also gets one line on shims: a breaking change that can keep the
old form working goes through `release.deprecations` first, so its removal lands in a release a
person chose.

The direction template's prompt becomes: `<What would make the next major release: the new
direction, or the body of capability that changes how the product is used, and the milestones it
waits on. A major is a person's decision, never added up from the changes' impacts. "None planned"
is an answer.>`

**The two nits.** R18: `requirements()` finds the section's first top-level `<n>.` line, and from
there on doesn't count an indented `R<n>` line without a list marker as an item. If no `R<n>` item
is left, the section is plain. This is the factory's rule (`_plain_section()`) for the case the nit
names. R19: `cli_status()` builds `fixing` from `a["holding"]` instead of `a["open"]`.

### Boundaries

- **Always:** a breaking change is named as one in the notes, the JSON and the retrospective's
  counts, never folded into `minor`.
- **Asks first:** any major version, 1.0.0 included, through the release question that exists today.
- **Never:** rewrites a commit, tag, trailer or note that says `major`; refuses a major version
  because no direction doc plans it; edits this repo's direction doc, which only a retrospective
  writes.

## Contracts touched

- **Frontmatter `impact:`, a key hosts' histories hold (always Tier 2). This change alters what a
  release does with it.** One value is renamed and no longer raises the major version. Old values
  stay as written and are read by one function. The value is still read as text, and
  `stamp_shipped` and the factory's `_set_impact()` still edit it in place.
- **Close reads and writes nothing new.** `scripts/closing.py` changes only in how a late change's
  line joins a release's notes. No push, lock, lease or tag rule moves.
- **Metrics trailers: extended, never redefined.** `Sdlc-Landed`'s `impact=` and `proposed=` may now
  say `breaking`. Old lines keep their meaning, and the parser returns them as written.
- **`run_records.py` is pure, and a name it defines is defined in no factory script.** The new pair
  and function import nothing, and the factory calls them as `run_records.<name>`.
- **`TEMPLATE_READS` gets an entry in the change that makes the script read a heading.** R14 does
  this. No config key changes, so `RETIRED_KEYS` stays empty.
- **Shims are registered in `.sdlc/deprecations.toml`, but a reader of history isn't a shim.** The
  reading of `major` is kept for good, so it has no entry.
- **Release never reads the register.** `next_major` reads the direction doc alone.
- **A tracker gets a dict and never reads `.sdlc/`.** Only the vocabulary's content changes.
- **WAIT steps.** No question, answer or approval changes. Release's Step 1 shows one more fact.
- **Skills' rules.** No new command, so no new `allowed-tools` rule and no new key to read.
- **The shape of shipped docs.** The direction template keeps its heading and one `<…>` prompt.
- **Windows.** The new tests of pure functions are marked `portable`.

## Alternatives rejected

- **Only cap the bump, and keep the name `major`.** This is the subtraction: delete the major branch
  in `next_version()` and rename nothing. It fixes the arithmetic with a far smaller diff. But the
  value would then say `major` on a change that makes a minor release, and the word is what misled
  the reader on 2026-12-23.
- **Drop the value and keep no signal.** A removed skill would then sit inside a minor release's
  notes looking like any other line.
- **Accept `major` at ship as another word for `breaking`.** Two words for one thing would last for
  good, and a person typing `major` probably expects a major release. The refusal tells them how to
  get one.
- **A `[release]` key for strict SemVer.** No host has asked. `--version` already lets a host follow
  SemVer by hand, and a key can be added later without changing what `breaking` means.
- **Refuse, or warn about, a major version the direction doc doesn't plan.** That turns a fact into
  a rule. The person sees the text and decides.
- **Rewrite `impact: major` in history, or in shipped folders.** History is the copy a host relies
  on. Reading it costs one function.
- **A `### Breaking changes` heading.** Git strips it from the tag's message.
- **A `{{breaking}}` placeholder in the changelog template.** Every host with its own template would
  lose its breaking changes until it added the placeholder.
- **Turn `major` into `breaking` inside `metrics.parse_trailers()`.** The parser would then no longer
  return what a commit says. The one walk over closed changes does it instead.

## Verification

Run by the factory or the gate, with no person present:

- `uv run --group dev pytest -q tests/test_release.py tests/test_release_units.py
  tests/test_release_pull_request.py tests/test_retro.py tests/test_land.py tests/test_train.py
  tests/test_autopilot.py tests/test_archive.py tests/test_metrics.py tests/test_bugs.py
  tests/test_setup_lifecycle.py tests/test_feature_map.py`: all pass.
- `uv run --group dev pytest -q -m portable`: all pass, as on CI's Windows job.
- `uv run --quiet --script scripts/sdlc.py drift`: nothing reported in this repo.
- `./check.sh`: green.
- The two `checks.md` sections, read-only `grep`s over the files R16 and R17 name: each exits 0.

The person's, never a requirement's check:

- After it lands, run `uv run --quiet --script scripts/sdlc.py release --check` on `main` in this
  repo. The version proposed is a minor or a patch, any breaking change leads the notes, and
  `next_major` shows the direction doc's text.
- The skills' cases for `ship`, whose skill this edits, with `sdlc.py run-cases`. It is a paid run,
  so it is the person's choice.
- This change's own impact is probably the first `breaking` one. Shipped by hand, its own script
  takes `breaking`. Landed by the factory, the version already running takes `major`, and the next
  release reads it as `breaking`. Both are right.

