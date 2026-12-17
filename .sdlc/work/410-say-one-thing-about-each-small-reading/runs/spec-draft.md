---
id: 410
slug: say-one-thing-about-each-small-reading
kind: spec
created: 2026-12-17
updated: 2026-12-17
---

# 410 — A missing serves: line, the tracker's refusal and a command written message-first each read one way · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-15-1

1. R1. With a product doc, an open change whose intent has no `serves:` line gets no `serves:` error from `serves_errors()`. So `vet`, `status` and the board report nothing about the line. In `tests/test_sdlc.py`, the parametrized `test_with_a_product_doc_every_open_change_says_what_it_serves` has its `(None, "plan", ...)` row changed to expect no error. That row fails if `serves: missing` (or any `serves:` detail) comes back.
2. R2. Every other `serves:` check is kept as it is. A product doc plus `serves: []` gives `serves: empty`. `serves: [none, O1]` gives `serves: none can't be mixed with outcomes`. An id the doc doesn't have gives `serves: 'O9' isn't an outcome in the product doc`. A line with no product doc gives `serves: set, but there is no product doc`. The checks are the same parametrized test's other rows and `test_serves_with_no_product_doc_is_an_error`, which fail if any of these stops being reported.
3. R3. A change with a product doc, no `serves:` line and nothing else wrong, at `stage: build`, gets no `fix: serves…` from `needs_of()`. Its `column()` is not Needs you for that reason. A new test in `tests/test_sdlc.py` loads such a change with `load_change()`, passes it through `needs_of()` and `column()`, and fails if a `serves` need appears. This is the O3 move: what the build question's yes already covered doesn't come back as a stop.
4. R4. The build question words a draft with no `serves:` line the same way as `serves: none`. `factory.serving_clause("", OUTCOMES)` and `factory.serving_clause("none", OUTCOMES)` both return `"serving no outcome"`. A new assertion beside the existing ones in `tests/test_factory_seed.py` (around line 537) fails if the missing case gets other words or no clause.
5. R5. `retro` reads history the way it does today. A closed change with no `serves:` line is in the product pass's `unlinked` and never in `none` or `_none_themes()`. A change with `serves: none` is in `none`. The check is the existing assertion at `tests/test_retro.py:1621` (`product["unlinked"] == ["002-b"] and product["none"] == ["003-c"]`), kept unchanged. It fails if a missing line is ever counted as `none`.
6. R6. Each change is still held to the product doc on its own branch. `test_a_change_owes_serves_only_once_its_own_branch_has_the_product_doc` currently shows this with the `serves: missing` error. It is changed to give both changes `serves: [O9]` and to assert exactly one `serves: 'O9' isn't an outcome` detail: the one from the branch that holds the doc. The test fails if a change on another branch is checked against a doc it has never seen.
7. R7. The docs stop saying a missing `serves:` line is a problem or required. The `docs/REFERENCE.md` sentence "`sdlc.py vet` reports a missing line and an id the doc doesn't have" now says that `vet` reports an id the doc doesn't have, and that a change with no line reads as serving no outcome. The rest of that paragraph keeps its point that each change is held to the doc on its own branch. `skills/setup/SKILL.md` Step 6 no longer asks to name the open changes `check` reported for a missing line. `skills/setup/drafts.md` no longer says "every open change needs a `serves:` line". It now says each new intent proposes one, and a change with none reads as serving no outcome. The comment in `scripts/sdlc.py`'s `analyze()` ("owes no `serves:` line") and the docstrings of `serves_errors()` and `retro.py`'s product pass ("`unlinked`, from before the doc") say what the code now does. The check is a `checks.md` section, *Docs read a missing serves: line as no problem*, whose greps fail if any of the retired sentences is still there.
8. R8. The GitHub tracker's refusal of an issue number that a locally numbered open change already holds names `[archive] target`, the setting that decides numbering today. It never names the retired `ids = "local"`. The refusal refuses the same calls and closes the same issue as before. `test_an_issue_number_a_local_folder_holds_is_refused` in `tests/test_archive.py` gains assertions that stderr holds `` `[archive] target` `` and does not hold `ids =`. Its existing assertions (`already holds, so closed it`, the issue closed as not planned, no folder made) stay and fail if the refusal itself changes.
9. R9 (nit 2026-12-15-1). `scripts/metrics.py`'s `COMMAND_RE` matches a user entry that starts with `<command-message>…</command-message>` followed by `<command-name>/`, as well as one that starts with `<command-name>/`. A non-plugin slash command recorded message-first is then a `human` event with `command: True`. Its words are counted as `1 + len(args)` and never from its tags, and it adds to the stage's `command` count, not to its stops. A new test in `tests/test_metrics.py` is built from the shape `tests/test_guard.py`'s `typed()` records (`<command-message>reload-plugins</command-message>\n<command-name>/reload-plugins</command-name>\n<command-args></command-args>`) and mirrors `test_another_slash_command_is_not_a_stop`. It fails if that entry counts as a stop or as typed words. The existing `tests/test_guard.py` suite passes unchanged, since `guard.py` strips the message block before using `COMMAND_RE`.

## Design

**Choice: a missing `serves:` line reads as serving no outcome at the question, in `status`, in `vet` and on the board.** The factory's question already says this. In `factory.py`, `serving_clause()` is called with `meta.get("serves") or ""` (around line 11270), and an empty value gives `serving no outcome`. So the person has already approved "serving no outcome", and the question keeps its words. Only `sdlc.py` disagrees, so only `sdlc.py` changes:

- `serves_errors()` (`scripts/sdlc.py:1286`): the `if serves is None:` branch for a repo with a product doc returns `[]` at every stage. The `stage` parameter is then unused and is removed along with its one call site (`load_change()`, line 1246). The no-product-doc, empty, mixed and unknown-id branches stay word for word (R2).
- `load_change()` still stores `rec["serves"] = None` for a missing line. The value is not rewritten to `["none"]`. That keeps the record true to the file, which is what `retro` needs (below).
- `needs_of()`, `column()`, `status` and the board need no change. They show whatever `problems` holds, and that no longer holds this error (R3).
- `factory.py`: no code change. The docstring of `serving_clause()` says `serving no outcome` covers `none` *or no line*, and R4 pins it.

**How a host's existing intents and retrospectives read.** Closed changes are unaffected. `_change_record()` never ran `serves_errors()`, and the check already skipped `shipped` and `dropped`. An open change that has been showing `serves: missing` stops showing it. Its intent needs no edit, and if the person later adds a line it is checked as before. `retro` keeps its split: `unlinked` is a change with no line and `none` is a change that said `none` (`retro.py:343-344`). Only `none` feeds `_none_themes()`. Folding a missing line into `none` there would turn every change from before the product doc into a deliberate "serves nothing" choice and group it by theme, which would misread a host's history. So the split stays. The docstring stops saying `unlinked` means "from before the doc", because new changes can be in it too. The retro skill already words it as "closed changes with no `serves:` line" and already treats a growing share of `none` and `unlinked` as a finding (`skills/retro/SKILL.md:198, 333`). A missing line is raised there, as a pattern for a person to judge, not as a format problem on one running change.

**Intent and build skills: no change.** Both already propose the line and neither requires it. `skills/intent/SKILL.md` (lines 142-151): "Propose the `serves:` line yourself … Ask no question about either". `plugins/factory/skills/build/SKILL.md` S2: "`serves:` (only with a product doc)". Only setup's docs called the line required (R7).

**Tracker refusal (`scripts/trackers/github.py:279-280`).** No config key named `ids` exists any more. `ids_mode()` (`scripts/sdlc.py:7485`) decides numbering from `archive.target` alone, and `docs/REFERENCE.md` *Numbering* says so. The tail of the message becomes ``Keep `[archive] target` off "github" until those changes are closed``. The return value, the `drop()` call and the `what` clause are unchanged. The tracker still reads nothing from `.sdlc/`. The words are fixed text.

**`COMMAND_RE` (`scripts/metrics.py:292`).** It becomes `^\s*(?:<command-message>[^<]*</command-message>\s*)?<command-name>/`. The message block's pattern is the one `guard.py`'s `MESSAGE_RE` already uses, so both readers accept the same shape. `guard.py` keeps its own strip, which it needs before its anchored `SKILL_RE.match` and `TEXT_COMMAND_RE`. Running `COMMAND_RE` on text that has already been stripped matches exactly as before. Plugin skills were already caught message-first by the unanchored `SKILL_RE.search`. This fixes non-plugin commands only. `_words()` already counts a command as `1 + args`, so no other line changes. `test_guard.py:115` still holds: `guard.py` defines neither regex.

**Boundaries.** The change always keeps every other `serves:` check, every trailer's format and every refusal the tracker makes. It asks the person first before it would change what `needs_of()` treats as a need, which is the bug's fallback ("Needs you lists decisions only"). It never edits a host's intents, never rewrites `retro`'s `unlinked` as `none`, never touches `defaults/` or `guide/` (so no `sdlc.py record` is due), and never adds a config key.

## Contracts touched

- **"A change to what something a host already has means" is Tier 2 (`.sdlc/SDLC.md`).** The `serves:` key's meaning is unchanged: outcome ids, or `none`. What changes is that its absence is no longer an error on an open change. The intent is Tier 2 for this reason. A host's history reads the same, because `retro` keeps `unlinked` apart from `none` (R5) and closed changes were never checked.
- **Metrics: the event list and trailer format are a contract to extend, never redefine (`scripts/metrics.py` docstring).** There is no new event kind, field or trailer key. One more recorded shape is read as the `human` event's existing `command: True`. Future `Close` commits may count a non-plugin command typed message-first as a `command` instead of a stop, which is the correct reading. Past trailers are never rewritten.
- **A transcript's shape is read, not assumed (`.sdlc/REVIEW.md`).** R9's test is built from the message-first shape that `tests/test_guard.py`'s `typed()` already pins as the way Claude Code records a typed command.
- **A tracker never reads `.sdlc/`; `scripts/trackers/` is on `[review] sensitive`.** Only a string literal changes, and the refusal path is pinned by the existing test plus R8's assertions.
- **The user-only guard loads `metrics.py` as its transcript reader.** `active_skill()` strips the message block before matching, and the wider regex still matches stripped text. `tests/test_guard.py` passing unchanged is the check.
- **A doc's claim the change made false (`.sdlc/REVIEW.md`).** R7 lists every sentence a grep for `serves:` turned up that the change makes false. `defaults/PRODUCT.md`'s note ("names the outcomes it serves on its intent's `serves:` line (or `none`)") stays true, because the intent skill still proposes the line, so it is left alone.

## Alternatives rejected

- **Have the question say the line is missing and keep the `vet` error.** The person would see "no `serves:` line" before the yes, and then the running change would go to Needs you for the very thing they approved. That doesn't move O3. Fixing it would mean `start` refusing a draft without the line, which adds a stop to every seed whose intent-writer left it out.
- **Read a missing line as `none` everywhere, `retro` included.** This would make `_none_themes()` group every change from before the product doc as a deliberate "serves nothing" choice, and would empty `unlinked`. It rewrites how a host's history reads, which is exactly what SDLC.md's Tier 2 rule warns about.
- **Store `["none"]` in `load_change()`'s record for a missing line.** `status --json`, the board and the open-change half of `retro` (`stale`, `outcomes[o]["open"]`) would then report a value the file doesn't hold.
- **Make `needs_of()` skip format problems** (the bug's "if it recurs" fallback). That changes what every problem means for the board and `status`. It is broader than this bug, and it is the person's call if it comes back.
- **Bring back an `[archive] ids` key so the old advice works.** Numbering follows the tracker on purpose, and two schemes in one repo hand out a number twice (AGENTS.md, *Numbering*).
- **Replace `guard.py`'s `MESSAGE_RE` with the wider `COMMAND_RE`.** `guard.py` still needs the strip for its anchored matches, so this would be churn on a guard with no gain.

## Verification

- `./check.sh` passes: ruff, the format check, the full pytest run and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_sdlc.py -k "serves or product_doc"`: every row passes. The missing-line row expects no error, and the empty, mixed, unknown and no-doc rows still expect theirs.
- `uv run --group dev pytest -q tests/test_factory_seed.py -k serving tests/test_retro.py -k product`: passes. `serving_clause("")` equals the `none` wording, and `unlinked` and `none` stay apart.
- `uv run --group dev pytest -q tests/test_archive.py::test_an_issue_number_a_local_folder_holds_is_refused`: passes, with stderr naming `` `[archive] target` ``.
- `uv run --group dev pytest -q tests/test_metrics.py tests/test_guard.py`: passes. The message-first command counts as a command and not a stop, and the guard suite is unchanged.
- `checks.md`, section *Docs read a missing serves: line as no problem*: each grep for a retired sentence finds nothing, and the grep for REFERENCE.md's new sentence finds it.
- For the person, optional and unpaid: in a host with a product doc, an open change with no `serves:` line no longer shows `serves: missing` under `sdlc.py status`'s Problems or the board's Needs you. No check here needs `run-cases`.

