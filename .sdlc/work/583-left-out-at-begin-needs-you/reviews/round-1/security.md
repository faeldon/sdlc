I've read the diff, the change's records and the gate record. The verdict follows.

VERDICT: PASS

## Notes

**Where outside text comes in, and what it can reach.** The diff takes in one piece of text from outside: the reason `_bring_up_behind()` builds for a change it leaves out, `couldn't be brought up to date on <base>: <why>`. `<why>` comes from `fresh_branch()`, meaning git's or `sdlc.py base`'s output, and it can hold file names from the change's own conflict. That text now goes to three places:

- **The change's `runs/land-step.md`, through `land_step_text()`.** Each problem is written as `' '.join(p.split())`, which turns every newline and other whitespace into single spaces. A file name with a newline in the reason can't add a fake `STEP:`, `AFTER:` or `- PROBLEM:` line to the record, so it can't fake a stop or hide one. `AFTER: begin` is a fixed constant (`BEGIN_AFTER`), never taken from input.
- **`runs/ejections.jsonl`, through `_record_ejection()`.** The row is JSON and the reason isn't in it: only the cause `refusal`, a fixed word, and the train's `began`.
- **`needs_of()`, which shows it on the board and in `status`.** The board builds every node with `textContent`, so no HTML gets in. In `status` it is plain terminal text. Only commas are turned into semicolons there, which affects the wording only.

**STRIDE, briefly:**
- Spoofing / elevation: none. No new caller, permission or command is added. The `/sdlc:ship …` / `sdlc.py resolve` text in the need is advice for the person to read. Nothing runs it.
- Tampering: the write paths come from the train's own state (`state["changes"][name]["worktree"]`, `work_rel()`, the change name). Earlier train steps already write to those same paths. No new path comes from outside.
- Repudiation: this is an improvement. A begin that leaves a change out now leaves a record and an ejections row where before it left none.
- Information disclosure: the reason is the change's own git and conflict output, written to the change's own folder. No secrets, tokens or environment values are added.
- Denial of service: none. There is one record per change left out, and any write failure comes back as a problem instead of an exception.

**Destructive operations:** none added. Begin's left-out path still commits nothing, moves no branch and edits no register entry. It only writes the two uncommitted `runs/` files, as the intent's Constraints require. A begin that refuses outright still records nothing, and `test_a_change_left_out_at_begin_records_its_stop` checks that.

**The `_record_land` change:** the new `after` argument is used only for `stop` and `eject`. For any other step it is reset to None, so no other caller can get a stray `AFTER:` line. Callers that don't pass it behave as before.

**Low / Info:**
- Info: `status` prints the begin reason, git output included, to the terminal. In theory a file name carrying terminal escape characters could reach the terminal this way. The board's problem lines were already shown the same way before this change. It is not exploitable beyond what the change's own author could already do with their own conflict, so no action is needed.

**Dependencies, secrets, model features:** no new dependency, no secret in the code, tests or artifacts, and no model output on this path.

**What I checked:** I read `intent.md`, `decisions.md`, the `round-1.gate.md` record (PASS, round scope), the full diff, `land_step_text()`, `read_land_stop()`, `PROBLEM_RE` / `AFTER_RE`, and where `_bring_up_behind()` builds the reason. I didn't run the gate.
