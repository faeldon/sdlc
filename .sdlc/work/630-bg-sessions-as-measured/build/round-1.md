I rewrote the "Why each agent is a `claude -p` of the factory's own" paragraph in `plugins/factory/README.md` with what the 2026-12-27 spike measured. The full gate ran last through `factory.py check 630` and printed `✔ Validation passed`, but I piped it through `tail`, so the exit status I saw isn't a reliable record. The script's gate record (`build/round-1.gate.md`) gives the verdict.

**Slice built (Tier 1, documentation only):** the opening sentences and the verdict are unchanged. The new middle says, naming claude 2.1.352 and 2026-12-27:
- `--bg` refuses `--print`. Without it, it accepts `--output-format stream-json` silently and prints no stream; `claude logs` shows the terminal's screen.
- It ignores `--session-id` and picks its own, so the factory couldn't choose the id it resumes.
- Its `cost-state` reaches the transcript only after `claude stop`, and the session sits idle or done with a live process until then.
- On a one-word prompt, same checkout and model, a `--bg` session read 26% more input tokens and cost 7.6% more than `claude -p`. The paragraph calls this a single sample, and says the working directory moved the cost more than `--bg` did.
- The old claim that a background session "runs in a worktree of its own" is gone. It now says the spike's session ran in the directory it was started in, and that `claude rm` deletes a session's worktree when it has one.

What the spike only inferred (why `--bg` reads more tokens, a wrapper reading the transcript instead of a stream) is left out. `docs/FEATURES.md` still marks `flag:--bg` as `keep`, and no code, test or setting changed.

**Notes source:** the intent points to `.sdlc/reports/notes/2026-12-27-11.md`, but I couldn't find that file in this worktree or the main checkout. Every figure comes from the intent's Problem and Approach sections instead.

**How each requirement is proved:** this is prose only a deliberate revert could undo, so there are no suite tests and no broken runs. Each requirement is a `checks.md` check, and all three pass with no warnings:
- **The measured facts:** the version and date, the `--print` refusal, the ignored `--session-id`, the `claude stop` cost timing, the 26% and 7.6% figures, and "a single sample".
- **The worktree correction:** the old phrase is absent, and "ran in the directory it was started in" and the `claude rm` sentence are present.
- **The verdict:** "the factory keeps its own call" still stands in the README, and FEATURES.md still says `` `flag:--bg` (keep) ``.

**Lists your docs restate:** `git grep` for `--bg` and "background session" across `README.md`, `docs/`, the factory README and `.sdlc/PRODUCT.md` found only this paragraph and the `keep` marker. PRODUCT.md's principle names background sessions but makes no worktree claim.

The `check` run warned that the gate mirror's Actions budget runs out today (2026-12-27); raising it by $162 would carry it to the month's reset.

No `plan.md`, no `notes.md` lines, no decisions.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff changes one README paragraph's prose and adds the change's `checks.md`; no code, test, prompt or config changes, so no runtime behaviour can differ.

## Evidence

```
$ git grep -n -e "--bg" -e "background session" -- README.md docs plugins/factory/README.md .sdlc/PRODUCT.md
$ uv run --quiet --script scripts/sdlc.py accept 630 | grep -E '"(passed|warnings)"|checks.md'
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 630 2>&1 | tail -15
```
