---
id: 660
slug: reports-reads-and-fixed-nits
kind: spec
created: 2026-12-28
updated: 2026-12-28
---

# 660 — A builder's report survives, a read never waits, and a fixed nit isn't filed · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-28-28

**A builder's own report survives (2026-12-28-23, #658)**

R1. When a builder session (or a resolver session, `EDITS_ROLES`) writes its report to the step's target itself and no reply holds `## Evidence`, `agent` files the target as the session left it, not the last reply. The test has the shape #658 reports: a `patch` session writes `build/patch-1.md` with two `- BUILT: D<n>:` lines and `## Evidence`, then ends with a one-line message pointing at that file. The test also runs a second shape: the closing message is a short bullet summary that names "evidence" but has no `## Evidence` heading. In both, the filed `build/patch-1.md` keeps both `BUILT` lines and the Evidence section. The test is `test_a_builder_s_own_report_is_never_filed_over` in `tests/test_factory_agent.py`, and it fails while the last reply wins.

R2. The same holds for a task that adds its reply to the target (`fix`, `patch-fix`). Where the session added its own report after the text the target held as it started, and no reply holds `## Evidence`, the report is filed once, after that earlier text. It is never repeated, and the closing message is never added. `test_an_appended_report_the_builder_wrote_is_filed_once` (`tests/test_factory_agent.py`).

R3. The session's own write is kept only in four cases at once: no reply holds the role's answer (`holds()`); the target's bytes differ from what they were as the session started; what the session wrote holds `## Evidence`; and the role is in `EDITS_ROLES`. Otherwise the reply is chosen as today:
- a reply holding `## Evidence` beats the file;
- a target the session didn't change, or one it wrote without `## Evidence`, files the last reply;
- a reviewer's target is never read this way.

`test_the_session_s_write_is_kept_only_when_no_reply_holds_evidence` (`tests/test_factory_agent.py`) covers each of these cases.

R4. A kept write passes the same passes a reply does before it is filed: `_own_folder()`, `_placeholders()`, then `_host_redacted()`. `agent`'s output says the report was the session's own write (`"own_report": true`). A test fails if a machine path the session wrote into its report reaches the filed file unmarked, or if the key is missing. `test_a_kept_report_is_redacted_as_a_reply_is` (`tests/test_factory_agent.py`).

R5. A patch round whose ask names answers (`ANSWER: D<n>` lines) never reaches `done` while its report lacks an unfenced `- BUILT: D<n>` line for one of them:
- `patch-verdicts` names `mend` for the builder, its problem starting with the report's path and naming each missing id;
- once the builder was mended, it names `stop`, its `why` naming the ids;
- a report holding a line for every answer goes on exactly as today;
- a `- BUILT:` line inside a code fence counts for nothing.

The test is `test_a_patch_report_without_its_built_lines_never_reaches_done` (`tests/test_patch_round.py`), built on the #658 shape. Without it, the round reaches `done`.

R6. The builder's mend for R5 is sent `prompts/mend.md`'s new `built` part, naming the missing ids and asking for the whole report again: one `- BUILT: D<n>: <what you built>` line for each answer the code now follows, ending with `## Evidence`. It is never sent the `evidence` part, which says the script reads none of the reply's lines. `test_the_built_mend_names_the_missing_answers` (`tests/test_patch_round.py`).

R7. Every patch prompt that sends answers asks for the `- BUILT:` lines. The sentence moves from `prompts/patch.md`'s `main` part into its `answers` part, so a train round sent answers is asked for them too. Check: the `checks.md` section `## The patch answers part asks for BUILT lines`.

**A read outside the checkout never waits (2026-12-28-22)**

R8. A Bash call that `slot_free()` reads as a slot-free read takes no machine slot when a path word names a regular file outside the folder it runs in, wherever the file is. This holds for an absolute path, a relative path with `..`, and a link out of the checkout, and for each of `cat`, `head`, `tail`, `grep`, `wc`, `sed -n <lines>p` and `ls`. The test is `test_a_read_of_a_regular_file_outside_the_checkout_is_slot_free` (`tests/test_machine.py`), and the call is held without the change. It includes `cat /tmp/<log> | tail -5` against a file under the test's own temporary directory.

R9. A path word still holds the call in each of these cases, by `test_a_read_of_anything_but_a_regular_file_holds_its_slot` (`tests/test_machine.py`):
- it resolves under `/dev`, `/proc` or `/sys`;
- it resolves to anything that isn't a regular file: a FIFO, a directory, a socket;
- it names nothing that exists;
- it starts `~`, which the shell expands and the script can't see.

A link to `/dev/zero` is judged by where it resolves.

R10. The acceptance checks' read-only list is unchanged. `landing.read_only_command()` still refuses an absolute path, a `..` and a link out. A call holding an off-list program, a redirect, a substitution or a glob still holds its slot, whatever files it names. A word set aside under R8 never changes how the list reads a program or a flag. `test_the_acceptance_list_still_refuses_a_path_outside_the_checkout` (`tests/test_machine.py`).

R11. The docs that say what a slot-free read is now say a regular file outside the checkout is read slot-free, and `/dev`, FIFOs and directories are not. These are the factory README's *Per-command slots*, `plugins/factory/MACHINE.md` and `docs/REFERENCE.md`. Check: the `checks.md` section `## The docs say a read outside the checkout is slot-free`.

**A nit a done patch round fixed isn't filed (2026-12-28-29)**

R12. A weighed nit is read as `fixed` when a done patch round's direction names its finding id (`F<n>`) as `findings.md` numbers it. The direction is the person's patch words, or a carried fix's words (`read_patch_words()`). The nit's reason is `PATCH_FIXED_REASON`, "fixed by patch round <k>, whose direction names it", and it has no `file`. That nit then appears in none of these:
- `land_parts()`' `nits` ("Agents' nits to file");
- `nit_findings()`' count;
- `entries.md` as the landing writes it.

A nit the direction doesn't name is still filed. The test is `test_a_nit_a_done_patch_round_fixed_is_not_filed` (`tests/test_land.py`), with 657's shape: a security nit F2 named by patch round 1's words, beside a nit F3 that isn't named. It fails while F2 is listed.

R13. Only a done round's direction counts (`done_patches()`). A running, stopped or set-aside round naming the id changes nothing. So does an `F<n>` that names no section, a section whose `By:` is no factory reviewer, or a finding that isn't a nit. A nit weighed `high` value or `L` cost keeps its `note` and is carried to notes.md as today. `test_only_a_done_patch_round_s_words_mark_a_nit_fixed` (`tests/test_factory_loop.py`).

R14. `findings.md`, as the landing amends it into the change, gives such a nit `Disposition: fixed` and its reason, even when no landing round was reviewed. Its `F<n>` ids are unchanged. `test_the_landing_s_findings_say_a_patched_nit_is_fixed` (`tests/test_land.py`).

**A planted shot never stands in for one not taken (nit 2026-12-28-28)**

R15. `shots()` removes each wanted PNG before its shoot command runs. A command that exits 0 and writes nothing then gives the record a `problem` naming that PNG, even when a file of that name stood there before. A PNG it can't remove is a `problem` too, and its command never runs. `test_a_planted_png_never_stands_in_for_a_shot` (`tests/test_factory_ui.py`) fails while the planted file passes.

## Design

**The report `agent` files (`cmd_agent()`).** Just before `_claude()` runs, `cmd_agent()` reads the target's bytes, or `None` when the target isn't there. This applies only for a role in `EDITS_ROLES`, the only roles with Write. After the session, the reply is picked as today: the last reply that `holds()`. When none does, a new helper, `own_report(start, target, append, role, task)`, reads the target as the session left it:
- A task that doesn't add to the target (`build`, `patch`, `rework`): the candidate is the whole file, when its bytes differ from `start`.
- An added task (`fix`, `patch-fix`): the candidate is what follows `start`, when the file still begins with it.

A candidate that `holds()` becomes the reply and goes through the same passes. For an added task, `before` is then `start`, not the file read again, so the session's write isn't doubled. Without a candidate that holds, `replies[-1]` is filed as today. `holds()`' docstring says it also picks the session's own write; it still says nothing about what the report means.

**The BUILT check (`patch_round.patch_verdicts()`).** It comes right after the report's evidence check and before a train round branches off, so it covers both kinds of round. A helper in `patch_round.py`, `unbuilt_in_report(folder, k, ask)`, gives back each `ask["answers"]` id with no unfenced `run_records.BUILT_RE` line in `build/patch-<k>.md`. It reads lines with `run_records.unfenced_lines()`, as `built_lines()` does. The `mend` and `stop` follow the evidence check's pattern, one mend a round (`patch_mended()`). The problem reads `build/patch-<k>.md: names no - BUILT: line for D3, D5, answers patch round <k> was given`, so `mend_problems()` keeps it by its path. `_patch_task()`'s builder mend picks `prompts/mend.md`'s `built` part when a problem holds that marker, else `evidence_mend()` as today. The new part is added to `PROMPT_PARTS`. Its mend cause is recorded as `other`, so `run_records.MEND_CAUSE_NAMES` and the retrospective's reading are unchanged.

**The slot rule (`slot_free()`).** Before a simple command goes to the list (or to the `sed -n` and `ls` branches), each argument word that isn't an option is set aside when it meets all of these:
- it names an existing path;
- resolved (links followed) from the folder the call runs in, it lies outside that folder;
- `os.stat()` says it is a regular file (`stat.S_ISREG`);
- it isn't under `/dev`, `/proc` or `/sys`.

The words left, the program and every flag among them, are judged exactly as today. Setting aside an argument never changes the program word or a flag. So it can't make a refused program, a refused git option (`--output` is refused by its prefix, glued value or not), or a grep follow flag pass. The only path it drops is one that bounds no load worth a slot. The working-directory rule (560 R4) is unchanged. `landing.py`'s `read_only_command()` and `_path_refusal()` are not edited.

**The patch-fixed nits.** `factory.patch_fixed_nits(root, folder)` gives back `{(role, text): k}`. For each done patch round `k`, it reads each direction of its ask through `read_patch_words()` and finds each `\bF(\d+)\b`. It looks up that `## F<n>.` section of `findings.md` (`FINDING_HEAD_RE`), keeps it only when its `By:` is one of `REVIEWERS`, and matches the section's text line to the nit whose `finding_pass(role, text)[1]` equals it. `agent_findings(rounds, patched=None)` takes that map. A weighed nit in it that isn't `note`d becomes `fixed` with `PATCH_FIXED_REASON`, in place of `recorded`, `minor` or the later-round reasons. The map is passed by:
- `landing.nit_findings()`;
- `landing.land_parts()`;
- `cmd_carry()` and the landing's `write_findings()`.

The landing's `write_findings()` now also runs when the map isn't empty, not only after a reviewed landing round. Numbering is untouched: `write_findings()` numbers in `agent_findings()`' order, which a disposition never moves.

**The shots (`shots()`).** In the shooting loop, `path.unlink(missing_ok=True)` runs before each command. An `OSError` there sets the record's `problem` (`couldn't clear <name> before shooting it: <error>`) and breaks out, as a failed shot does. Reusing a set already shot is unchanged.

**What it never does.**
- It never edits `decision.md`, so the approver's `- SHOWN:` notes stay as written.
- It never changes `spec.md`, `decisions.md` or a vouched record.
- It never trusts a builder's line about which finding it fixed.
- It never widens what an acceptance check may run.

## Contracts touched

- **Agents that judge have no Write; only the builder and the resolver edit.** The kept write is read only for `EDITS_ROLES`, which already write the target. The script still files it, after the same redactions. A reviewer's file is never read this way (R3).
- **`holds()` only picks which reply `agent` files, never what it says.** It now picks among the replies and the session's own write, by the same test. `verdicts`, `patch-verdicts` and `land-verdicts` still read the filed file. Its docstring says so.
- **The machine pool bounds load and grants nothing** (560). `slot_free()` still decides slots alone, after the permission rules decided the call. The acceptance checks' list stays as strict as it is (R10).
- **560 R4 moves, on purpose.** Its test pins that a read naming a regular file outside the working folder holds its slot. Those assertions flip, in `test_paths_are_judged_from_where_the_command_runs` and in `test_any_other_sed_or_ls_holds_its_slot` (`sed -n 5p ../outside/secret`, `/etc/passwd`, `out-link/secret`). This is the intent's outcome, not a side effect. The directory, `~` and `ls /` cases stay held.
- **Nits are disposed of by their weights and the rounds, never by a model** (`agent_findings()`). The new case rests on the person's words of a round that ended `done` (a patch round is never autopilot's, `NO_PATCH_AUTOPILOT`). It never rests on a builder's or reviewer's claim.
- **A patch round is the person's; one mend a reply a round.** The BUILT mend uses the round's one builder mend, then stops, as the evidence mend does.
- **Scripts run on Windows.** The new `os.stat()` and `stat` calls run on any platform. The FIFO test uses `os.mkfifo`, so it isn't marked `portable`.
- **A doc's claim the change made false** (REVIEW.md). Three docs say a slot-free read names no path outside the checkout: the factory README's *Per-command slots*, `MACHINE.md` and `REFERENCE.md`. They are edited (R11). `docs/FEATURES.md` is checked for the same claim.
- `plugins/factory/scripts/landing.py` is a `[review] sensitive` path. The change edits its nit reading and its `write_findings()` condition, never what it commits or pushes.

## Alternatives rejected

- **Refuse the step only, never keep the builder's write.** It would catch the loss, but it spends a mend rewriting a report already on disk, every time a builder writes its own. Keeping a write that holds `## Evidence` costs nothing.
- **Keep the builder's write only, with no BUILT check.** It fixes the one shape #658 shows. The repo's most frequent escape is a reader built for one shape (REVIEW.md), and a report can lose its lines other ways: written elsewhere, or answers left out. The check is cheap and reads records alone.
- **Let any role's own write stand.** Roles that judge have no Write, and widening this to them invites a reply forged in a file.
- **Change `holds()` to require `- BUILT:` lines.** `holds()` picks a reply; it must not judge one. The check belongs with `patch-verdicts`, which reads records.
- **The subtraction: loosen the acceptance checks' list to take outside paths.** An acceptance check runs unattended at the landing, where a path outside the checkout is a real reach. The slot rule needs nothing from it.
- **Bound a read's size outside the checkout.** A read inside the checkout is unbounded today. A bound would treat the same `cat` two ways for no measured cost, and the pool grants nothing anyway.
- **Expand `~` in a word.** The shell's expansion depends on its environment, which the script would have to guess.
- **Read a nit as fixed because its role's patch review didn't raise it.** A patch review reads only the round's diff and is never sent the earlier nits (`earlier_nits()` is for build rounds). It often doesn't run at all (`patch_review_due()`), so its silence proves nothing.
- **Read a nit as fixed from a builder's `- BUILT:` or `- FIXED:` line.** That is a model's word, which the intent's constraint rules out. `BUILT` lines name ledger ids, not findings.
- **Drop the approver's `- SHOWN:` note about the nit.** That needs matching the approver's free text to a finding. The note asks nothing and files nothing. Left for the person (see the questions).
- **A new mend cause for a missing BUILT line.** It would change `MEND_CAUSE_NAMES`, which the retrospective reads. `other` says enough for one case.

## Verification

- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_factory_agent.py tests/test_patch_round.py tests/test_machine.py tests/test_factory_loop.py tests/test_factory_ui.py tests/test_land.py`: every test passes, the new ones named in R1–R15 among them.
- `./check.sh`: green, with ruff, the format check, `--static`, the suite and `claude plugin validate --strict` all passing.
- The change's `checks.md` sections `## The patch answers part asks for BUILT lines` and `## The docs say a read outside the checkout is slot-free` exit 0, under `/sdlc:ship` or the landing's `factory.py accept`.
- The person's, when it next happens on a host: a patch round whose builder writes its own report files it with its `- BUILT:` lines. `/sdlc:status` then shows no `build answers` for that change, and a landing after a patch round that fixed a named nit lists it under no "Agents' nits to file".

