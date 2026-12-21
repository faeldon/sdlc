---
id: 510
slug: landing-preview-says-what-changed
kind: spec
created: 2026-12-21
updated: 2026-12-21
---

# 510 — The landing's question leads with what changed since the last one shown · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions, checked against the code in this checkout:

- `land_shown()` (`plugins/factory/scripts/landing.py`) renders one block per change. The block opens with `<change> — <title>` and `  Impact: …`. Next come the parts, each a two-space line `  <Head>:` with items `  - …` under it. Items can run past one line. A few single lines stand without a list (`  Host's probe: …`, `  Skills' cases (…): …`, `  Deploy after its close: …`, `  Cleanup after its close: …`). Blocks are separated by one blank line.
- `cmd_land_check()` is called only by the land skill (Step 0, Step 1's rerun after cases) and by autopilot's `land-check` step (`autopilot.py`'s `"check": ("land-check", "{ids}")`). No other script calls it.
- Today the land skill cuts the preview itself. There is no file holding the rest, so the cut ends "… <k> more lines, shown above". `factory.py` already has `_preview_cut(text, path)` (`PREVIEW_LINES = 40`) and `_write_atomic()`, and `_slot_dir()` is the git common dir.
- The factory's own state files that core never reads keep their names in `factory.py` or in the module that reads them (`MACHINE_HISTORY`, `COMMAND_SLOTS_OFF`), never in `run_records.py`. Core never reads this record.

Requirements:

R1. `factory.py land-check` without `--asking` writes nothing: no record and no text file are created, and an existing record and text file are byte for byte unchanged. Checked by `test_land_check_without_asking_writes_nothing` in `tests/test_land.py`, which fails if either file appears or changes.

R2. `land-check <NNN…> --asking` writes two files in the git common dir, each through `_write_atomic()`, and only when its batch is non-empty and not `clear`:
- the record, `sdlc-factory-land-shown.json`;
- the text file, `sdlc-factory-land-shown.md`.

It reads the record before it writes, and computes the difference against what was there before. An empty batch or a clear batch writes nothing. Checked by `test_asking_records_only_a_question_asked`, which runs `--asking` on a clear batch, an empty batch and a batch with a signal, and fails if a file appears for the first two or is missing for the third.

R3. The record is keyed by change. It holds:
- `asked`, the time in UTC (`YYYY-MM-DDTHH:MM:SSZ`);
- `batch`, the asked batch's change names in order;
- `changes`, mapping each change to its own `asked` and its block's `lines`, exactly as `land_shown()` rendered them.

A change shown in an earlier batch keeps its entry. At each write, an entry whose change `find_change()` no longer finds (landed, dropped) is removed. Checked by `test_the_shown_record_keeps_each_change_until_it_is_gone`, which fails if a change left out of the next batch loses its entry, or if a change whose folder is gone keeps one.

R4. `land-check` gives `changed`, read-only from the record, with or without `--asking`:
- `changed` is null when no change in the batch has an entry. That is a first showing.
- Otherwise it is text that opens with `What changed since each change's last landing question (its full terms below):`. It then has one item per change in the batch, in order, followed by one per change in the record's `batch` that isn't in this one.
- Changes are compared item by item, not line by line. An item is a `  - ` line with its continuation lines, or a line with no list under it, and it carries the part head above it.
- An item in the new block that the old block lacks is listed as `  + <Head>: <item>`. An item gone from the old block is listed as `  − <Head>: <item>`. Multiples count, so two copies of the same item are two items.
- Each change in the batch gets one of these:
  - `- <change> (shown <asked>): <a> added, <g> gone`, with the `+` and `−` lines after it;
  - `- <change> (shown <asked>): unchanged`;
  - `- <change>: new to the batch, shown for the first time`, when it has no entry;
  - `- <change> (shown <asked>): new to the batch, …`, when it has an entry but wasn't in the record's `batch`.
- A change in the record's `batch` that isn't in this one gets `- <change>: left the batch`.

Checked by `test_land_check_names_a_line_gained_between_two_questions`. It runs `--asking`, adds a `- SHOWN:` note to the change's `decision.md`, runs `--asking` again, and fails unless `changed` names `+ Shown at landing: <note>` under that change and names nothing else. Also checked by `test_changed_names_who_joined_and_who_left`, which asks over two changes, then over one of them plus one never shown, and fails unless `changed` names `left the batch` and `new to the batch, shown for the first time` for the right changes.

R5. The difference never changes the terms. `shown`, `question`, `details` and `typed` are exactly what they are today, record or none: `shown` is still `land_shown(batch)`. Checked by `test_the_terms_are_the_same_with_a_record`, which runs `land-check` on one batch with no record and again with a record whose entries differ, and fails if any of the four differs.

R6. `land-check` gives `preview`, the dialog's text for each yes option, cut by `_preview_cut()`:
- on a first showing (`changed` null), the text cut is `shown` itself;
- otherwise it is `changed`, one blank line, then `shown`.

With `--asking` and a written text file, the cut names that file: its path relative to the main checkout when the git common dir is inside it, otherwise absolute, `as_posix()` either way. The file holds exactly the uncut text. Without `--asking`, or when the file wasn't written, the cut names no file (`, shown above`). Checked by `test_the_preview_leads_with_what_changed_and_names_its_file`. It fails if the preview runs past `PREVIEW_LINES + 1` lines, if its closing line names another path, if the file's text isn't the uncut preview, or if a first showing's preview isn't `_preview_cut(shown, path)`.

R7. `--asking` refuses and writes nothing (exit 1, a `refusals` line naming why) in two cases: inside an agent's session (`AGENT_SESSION_ENV` set), and in a process `autopilot_running()` names. This way neither an agent nor autopilot can record a question no person was asked, and so make a line a person never saw read as unchanged. Without `--asking`, both still get the reading. Checked by `test_asking_is_refused_to_an_agent_and_to_autopilot`.

R8. A reading aid never blocks the landing:
- A record that won't read (missing, not JSON, wrong shape) counts as none, and a line goes on `warnings`.
- A write that raises `OSError` leaves `land-check`'s output whole, with the preview naming no file and a line on `warnings`.
- Neither one is a refusal.

Checked by `test_a_broken_shown_record_is_a_warning_never_a_refusal`, which fails on a nonzero exit or a missing warning for a corrupt record and for a read-only git common dir.

R9. The land skill's Step 2 asks from one `land-check <NNN…> --asking` run made at the start of the step:
- it takes the question, `details`, `typed`, `clear` and `preview` from that run's output;
- it uses `preview`, as printed, as the `preview` of each yes option;
- when that output is `clear`, the WAIT approves itself as Step 1 says.

`show the details` and the text fallback never run `land-check` again. Step 0 and Step 1's rerun stay without the flag. The skill's existing `Bash(… factory.py land-check *)` rule covers the call. `test_skills.py`'s `PREVIEW_NAMES["sdlc-factory:land"]` becomes `["`land-check --asking`'s `preview`"]`. Checked by `test_every_wait_names_its_preview` and `test_every_wait_asks_in_a_dialog` (the 40-line sentence stays word for word) in `tests/test_skills.py`, and by the rule-coverage tests there.

R10. The docs say what the code now does:
- AGENTS.md's WAIT invariant names `land-check`'s `preview` where it names `land-check`'s `shown` today.
- `cmd_land_check()`'s docstring says it is read-only but for `--asking`'s two files.
- The factory README's *Short questions, the full terms one answer away* names the record, the text file and that the preview opens with what changed.

A sentence like this breaks only by a deliberate revert, so the check is the `checks.md` section `## The docs name the landing's shown record`. Its one `sh` block exits 0 only while all of these hold:
- `grep -q "sdlc-factory-land-shown" plugins/factory/README.md`
- `grep -q "land-check\`'s \`preview\`" AGENTS.md`
- `! grep -q "land-check\`'s \`shown\`), and as text" AGENTS.md`

## Design

**The record and the text file.** `landing.py` defines `LAND_SHOWN = "sdlc-factory-land-shown.json"` and `LAND_SHOWN_TEXT = "sdlc-factory-land-shown.md"`, both in `factory._slot_dir(root)`. Only `landing.py` reads them, so under the rule in `tests/test_modules.py` they belong there, not in `run_records.py`.

Four functions, each small and pure where it can be:
- `read_shown(root) -> (dict | None, warning | None)` reads the record. Anything that doesn't parse into the R3 shape is `None` plus a warning.
- `shown_items(block) -> list[tuple[str | None, str]]` turns one change's block into `(head, item)` pairs. The head is the last two-space line ending in `:` that isn't a `  - ` item, or `None` before the first one. Each `  - ` line takes with it every following line that is neither a `  - ` line nor a head. Any other line is its own item.
  - The name clashes with the existing `shown_items(folder)`, the approver's notes. Call it `block_items()` so there aren't two meanings for one name.
- `shown_changes(batch, blocks, record) -> str | None` builds `changed` from the R4 rules. It compares each change's items with its entry's as `Counter`s and lists the `+` items in the new block's order and the `−` items in the old block's order.
- `write_shown(root, batch, blocks, text, now)` builds the new record (R3, pruned by `find_change()`) and writes the text file first, then the record, each through `factory._write_atomic()`. It returns the file's display path or `None`, and swallows `OSError` into a warning.

**`land_shown()` keeps its output.** It gains a sibling, `land_blocks(batch) -> list[str]`, the per-change blocks it already builds, and `land_shown()` becomes `"\n\n".join(land_blocks(batch))`. That makes R5 true by construction, and the record stores the same blocks the terms are made of.

**`cmd_land_check(root, idents, asking=False)`.** The early refusal (R7) comes before any work. Then everything runs as today up to `asked`. After that:
1. read the record;
2. `changed = shown_changes(...)`;
3. `text = shown if changed is None else changed + "\n\n" + shown`;
4. with `asking`, a non-empty batch and `not clear`, `path = write_shown(...)`;
5. `preview = factory._preview_cut(text, path)`.

The output gains `changed` and `preview` beside `shown`. Every other key is unchanged. `cli_land_check` gains `arg("--asking", action="store_true", help="the question is being asked: record what it shows")`.

**The skill.** Step 2 opens by running `land-check <NNN…> --asking` and asks from its output. Step 0 and Step 1 still run `land-check` plain, and Step 1 still shows the batch whole above. The WAIT's preview clause reads "`land-check --asking`'s `preview` (its `shown`, led by what changed since each change's last landing question, cut by the script and naming the file that holds it whole)". The 40-line sentence stays word for word because the test requires it: the script has now done the cut, and the rule still describes what the person sees.

**The cases from the intent:**
- **A patch round, an ejection or a put-back:** the change's entry is from the question that began the train, so its difference is what the patch round or the ejection's amend changed in its terms.
- **`leave one out`:** the next Step 2 names the change that was left out as `left the batch`, and the rest as `unchanged` unless something moved.
- **A person's step done:** a `checks` item gaining `(passed on the build as it stands)` shows as one `−` and one `+` under `Acceptance checks`.
- **Two questions with nothing between them:** every change reads `unchanged`.

**Edge cases.**
- Two sessions asking at once: the last write wins. This is a reading aid and the yes approves the full text either way. The atomic write means no reader ever meets half a file.
- A rerun of `--asking` right after a question (a context summary) diffs against that question, which is what the person last saw.
- Autopilot never passes the flag, and R7 refuses it if it ever does.

## Contracts touched

- **Every WAIT shows what its yes approves as its preview, cut past 40 lines to its approving part, naming where the rest is** (AGENTS.md, *Skills*; `test_every_wait_asks_in_a_dialog`, `test_every_wait_names_its_preview`).
  - What still holds: the preview still holds the whole of `shown`, after the difference, and the file it names holds all of it uncut. The yes still approves `shown` and `details` exactly (R5).
  - What the difference changes: what the first 40 lines show. On a repeat, the cut keeps the difference and the start of `shown`. Because the file holds the rest, the cut can name a path instead of "shown above".
  - AGENTS.md's example name changes from `land-check`'s `shown` to its `preview` (R10). That is a wording fix to the policy doc, not a change to the rule.
- **Confirm before writing; the named writes before a WAIT** (AGENTS.md, *Writes before a WAIT*). `--asking` writes before the landing's WAIT. That write:
  - is state in the git common dir, like the train state `train`'s reading writes in Step 0 before the same WAIT;
  - dirties no checkout, commits nothing, decides nothing, and no later step reads it as a verdict.

  So the design adds no artifact write before a WAIT, and I have not added it to the list of eight, which names writes to artifacts and branches. That is a judgment call, named in the questions: a person may want it listed.
- **`land-check` is a read-only reading run with no prompt** (AGENTS.md, *Your own skills' cases*, and the factory paragraph). Without the flag it stays exactly that (R1), and autopilot's call has no flag. The flag's run writes only the factory's own state, and it runs no host command beyond the ones it already runs.
- **The git common dir holds the factory's state, never a tree.** Both files are there. No `.sdlc/` path in any checkout changes.
- **The records ledger's reach.** Agents' Edit and Write tools work in a change's worktree, so an agent can't rewrite these files with them, and R7 stops the factory's own command from writing them in an agent's session. As with the records ledger, this does not hold against a shell command an agent aims at the git common dir. The difference is a way to read the terms and never the approval, so a forged record can mislead the opening lines but never narrow what the yes covers.
- **`landing.py` is in `[review] sensitive`.** The change is reviewed at full depth with the security reviewer, which is why R7 and the "never the approval" line are requirements rather than prose.
- **The scripts run on Windows.** Writes go through `_write_atomic()` (`newline="\n"`, UTF-8). The path in the preview goes through `as_posix()`. No new subprocess is started.

## Alternatives rejected

- **Shortening `shown` (the subtraction).** Dropping repeated parts from `shown` itself would take terms out of what the yes approves "as shown". The WAIT rules forbid that, and so does the intent's first constraint.
- **Moving the 40-line cut to show what's new.** The cut works by position on one text. Without a record of what was shown there is nothing to compare against, so any rule that picks "new" lines would be guessing.
- **Writing the record at `train --begin`.** That runs only after a yes. A `leave one out` or a no would leave no record, so the next question would diff against an older landing rather than the question the person last saw. The intent asks for the last one shown.
- **A separate command to record what was shown, run after the dialog.** It would have to rebuild `shown` a second time, and could record text that differs from what the dialog held. Making the run whose output is asked also be the one that records keeps the two the same.
- **Writing on Step 0's or Step 1's run.** Neither knows whether it is the run that will be asked: cases can run in between, and a clear batch asks nothing. Recording there would diff the real question against one never shown.
- **Keying by batch.** A change that leaves a batch (ejected, left out) and comes back in another would read as all new. That is exactly the case the intent names: a patch round, a put-back.
- **A plain line diff.** Without the part heads, an item moving between two parts, or two parts holding the same text, would read wrongly. Items with their part head say "a check passed" or "a note added" in the terms the person already reads.
- **The full text under `.sdlc/reports/`.** That folder ignores itself, but it sits in the main checkout's tree. The intent puts the record where the landing's state lives, and an agent's Write tool can reach a checkout's files more easily than the git common dir. One place for both files is simpler.
- **Treating `details` and the short `question` the same way.** `details` is the long question, mostly fixed clauses that change only when a part appears or disappears, which the difference already names. A `⚠ ` line in the short question for "changed since" would change a question's wording, which the intent keeps as it is.

## Verification

Unattended, the gate:

```bash
./check.sh
```

Healthy output:
- ruff and the format check are clean;
- pytest passes, including the new `tests/test_land.py` tests named in R1–R8 and `tests/test_skills.py`'s preview and rule tests;
- `claude plugin validate --strict` passes.

```bash
uv run --group dev pytest tests/test_land.py -q -k "shown or asking or changed or preview"
```

All selected pass, none skipped for a missing `uv` on a machine that has it.

The `checks.md` section `## The docs name the landing's shown record` exits 0 (R10).

By the person, once, on a real batch with a signal (the dialog is something only a person reads):
1. Run `/sdlc-factory:land`. The first question's preview reads as before, and its last line names `.git/sdlc-factory-land-shown.md` when it runs past 40 lines.
2. Choose `leave one out` for one change. The second question's preview opens with `What changed since each change's last landing question`, names that change `left the batch`, and names the rest `unchanged`.
3. Open the named file. It holds the difference, then the full terms.
4. Answer no.

