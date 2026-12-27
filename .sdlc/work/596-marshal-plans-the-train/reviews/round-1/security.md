VERDICT: PASS

## Notes

### Trust boundaries reviewed

The change adds one new source of untrusted data: the marshal's reply, which is model output. That model's prompt also carries text a change can shape: gate output tails, intent titles, file paths and the open instruction lines. I reviewed the reply from where it is filed to where it is acted on.

- **Spoofing and tampering.** The reply is vouched in the records ledger before it is written (`cmd_agent`, `_vouch`). `_settle_call()` stops the train on a reply the ledger doesn't vouch for. `runs/marshal-*.md` joins `RECORD_GLOBS`, so `forged_records()` also makes `land` refuse a stray or forged reply or checked record. Vouching is keyed by change, path and sha256, so copying one vouched reply over another call's path doesn't vouch it. `_next_call()` skips past any file already on disk, so a planted file can't collide with a real call's number. `marshal_prompt()` refuses to run when the target file already exists. A planted file therefore ends in a stop for the person, never in a ruling being acted on.
- **Elevation of privilege.** `agents/marshal.md` grants only `Read, Grep, Glob`. The session runs as `--agent sdlc-factory:marshal`, the same way the other judging agents run. `--role` accepts nothing but `marshal`. The agent never commits. Every step is still a `RUN_STEPS` command run by the script.
- **Widening the yes.** Every ruling is checked before it is acted on:
  - Rulings are limited by kind: the plan takes `ORDER` or `CONTINUE`, a fault call takes `FAULT` or `CONTINUE`, and `FAULT` is refused on any other call.
  - `order_refusal()` holds an `ORDER` to exactly the live changes, each once. It also checks `depends_on`, `[land] batch`, and that no train patch round is open.
  - `PUT BACK` and `FAULT` must name a live change.
  - After an `ORDER` or a `PUT BACK`, the tip is gated again before any close.
  - Under autopilot, `patching()` is still reached only when `state["by"] in TRAIN_PATCHERS`, so no ruling opens a patch round there.
  - The landing question now says the marshal may reorder, put back or stop the train, for two or more changes, so the yes covers what the loop ejects itself (`RUN_EJECTS += marshal`).
- **Repudiation.** Each call and its outcome is written to a vouched `marshal-<k>.checked.md`, kept in the train state and returned in the loop's exit JSON.
- **Denial of service.** Prompt injection, through a change's test output, can at worst make the marshal answer `PUT BACK` or `STOP`. Either one sends the change or the train back to the person and lands nothing, and the landing's yes covers both.

### Medium: the fault evidence check matches any substring

`plugins/factory/scripts/train.py:524-528`, in `_fault_refusal()`.
- **What's wrong:** `line not in tail` and `line in own` are substring tests on the joined text. An `EVIDENCE:` line as short as `FAIL` or `Error` passes both, as long as the named change has ever had a red attempt in its own vouched gate records, which most changes have.
- **What it allows:** a `FAULT` can then put a red tip on a change with no real evidence and skip the bisect. A wrong ruling could come from a mistake or from instructions planted in another change's test output, which goes into the prompt.
- **Effect:** in a person's or auto train, a patch round opens on the wrong change, and its builder is asked to fix a red that another change caused. Under autopilot, an innocent change is ejected.
- **Why only Medium:** the tip is gated again before any close and the patch is reviewed, so nothing lands unchecked. The cost is misplaced blame and a weakened check.
- **Fix:** compare each evidence line against whole stripped lines of the tail, e.g. `line.strip() in {t.strip() for t in tail_lines}`, both for the red attempt and for the change's own reds, and set a minimum length. `_fault_said()` (`train.py:633-640`) should use the same rule.

### Low: the red record behind a fault isn't vouch-checked when it's read

`train.py:453-461`, in `_red_tail()`.
- The evidence check reads the tip's red record without calling `vouched()`. `_own_reds()` does check it.
- The record entered `state["gates"]` through `_read_gates()`, which does check it. The only session that runs between the fault call and the reading that settles it is the marshal, which has no write tools, so this can't be exploited today.
- **Fix:** have `_red_tail()` return `[]` for an unvouched record, which makes the `FAULT` fall back to the bisect.

### Info
- Every new prompt input (paths from `git -z`, titles, instruction words, gate tails) goes into the marshal's prompt as is. That is acceptable because no ruling is acted on until the script has checked it, and the marshal's output is never the security boundary.
- `cmd_resolve()` (`train.py:3446-3452`) now lets `runs/marshal-*.md` files into a resolution's commit. A forged one would still be refused at `land` through `RECORD_GLOBS`.

### Done well
- With no reply, a reply that doesn't parse, or a refused ruling, the train goes on as it does today.
- A reply the ledger doesn't vouch for stops the train and names the file.
- Each call is a fresh session, so no state carries over between rulings.
- Nothing new is added to `ALLOW_RULES`, and the agent's tool list is exactly the three read tools.

### What I checked and ran
- Read the intent, the spec, the whole diff, the new agent and prompt files, and `build/round-1.gate.md` (PASS, scope round; its output tail went to the session that ran the check).
- Read `vouched()`, `_vouch()`, `forged_records()`, `_tip_red()` and how `cmd_agent` invokes `claude`.
- Looked through the evidence tests in `tests/test_train.py`. None covers a short substring of a line.
- Ran no tests and not the gate.
- `decisions.md` holds nothing I'm raising.
