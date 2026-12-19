
**Open questions answered (from the intent):**

- **Where `--model fable` goes:** on `start --for build`, which only shows it. After the yes, the person-only `factory.py fable <NNN>` records it (R8, R11). That record is the intent's "instruction recorded by a person-only command". The supervisor ledger was rejected because it never acts.
- **Effort on Fable:** one key, `[effort] fable`, defaulting to `high` (R2, R3).
- **How the sensitive builder is expressed:** as a key, `sensitive-builder`, with its test fixed in the script (`effort_for()`, R3).
- **A landing's builder fix:** yes, it keeps the build's model and effort. It is a resumed session, and R5 pins both from the vouched `runs/session-start.jsonl` row.

**Left for you:**

- **The spec-writer on Fable.** The intent's Outcome says Fable runs "the spec-writer and builder" on your word, but its Constraint says no Fable session starts without a question you answered that named it. The spec-writer's draft always runs *before* the build question. So the spec says the builder alone gets Fable by your word. The spec-writer reaches Fable only through the base branch's `[models]`, as it can today. If you'd rather treat the typed `--model fable` as consent for that pre-question draft, `FABLE_ROLES` gains `spec-writer` and `agent --task spec` takes the record from `start`. That relaxes the Constraint for that one run.
- **`[models]` naming Fable.** It is treated as standing consent, named in every question (R9) and refused only under autopilot. The alternative, refusing Fable in `[models]` for the builder and spec-writer, would change a key hosts already use.
- **Autopilot and a `[models]` Fable role.** `--begin` refuses (R13). The alternative is to run that role on its plugin default under autopilot and say so.
- **Explicit `medium` vs no flag.** The roles at "the model's default" are passed `medium` explicitly, so your own effort settings never reach a factory session unshown. That rests on `--effort` being accepted by every model a host names. Your check 2 settles it; `default` is the opt-out.
- **Question vs preview.** The question names Fable and its spend. Each role's model and effort are named in the preview, not the question text, so the question doesn't run to every role. Say if you want the efforts in the question too.
- **A hold approved before this lands** asks again once instead of starting (R12). The alternative is a shim keeping the old digest for holds already recorded.

**Nits:**

- Offered and left: 2026-12-19-1 (cost S, `_close_value()` in `plugins/factory/scripts/landing.py`). This design doesn't edit `landing.py`, so it's off this change's paths.
- Taken in: none.
