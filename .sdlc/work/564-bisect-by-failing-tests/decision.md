DECISION: READY

**Why:** R1–R15 each have a test or a `checks.md` check. All five round-1 reviews (code, test, behaviour, security, docs) are `VERDICT: PASS`. The reviewers' tests passed (65 and 31). There are no open Critical, High or Required findings, no `decisions.md` ledger lines and no disagreement. Only the three-test sample was run end to end by the reviewers. The two `checks.md` sections were read but not run. Round 1's gate was `Scope: round`, not a full gate. This change touches `train.py` and `check.sh`, which are `[review] sensitive`, so the landing should show it to a person.

**Open items**
- None. The NITs listed under *SHOWN* are minor and don't change any requirement.

**Decisions to confirm**
- None. `decisions.md` has no lines.

**What the person should see at the landing**
- SHOWN: `train.py` and `check.sh` are sensitive paths, and the change alters which tests gate a bisected prefix — a bisect pass is kept out of every landing cover by `covers()` (R7, R9), but it is the core of the safety argument.
- SHOWN: the code reviewer's NIT on `scripts/run_records.py` (`round_gate()` and the file-notes verdict read a land gate file's last attempt, which can now be a bisect) — display only, harmless.
- SHOWN: the security reviewer's NITs at `train.py:324` and `train.py:362` — a bisect entry with no `Bisects:` line isn't dropped explicitly, and a bisect gate's line in `runs/land-train.md` isn't marked as a bisect.
- SHOWN: the docs reviewer's NITs at `docs/REFERENCE.md:595` and `:3066` — the `SDLC_CPUS` list omits `bisect_check` and `land_rest`, and `gate_kind` doesn't mention `Scope: bisect` attempts.
- SHOWN: `check.sh --failed` ran about 105 s when no named test existed, because the xdist workers collect the whole suite first. It is still correct, but the saving is smaller there than for a real bisect step.

**A check only the person runs**
- PERSON: on the next real train whose tip is red, the person checks three things:
  - each bisected prefix's attempt reads `Scope: bisect`;
  - each takes seconds, not minutes;
  - the change at fault is ejected and the new tip is gated whole by `./check.sh` (spec Verification).

**For the person at ship**
- Look first at `plugins/factory/scripts/train.py`, in `bisect_for()`, `_tip_red()`, `covers()` and `_named_gate()`'s filter. Then look at `tests/failed_gate.py` and `check.sh --failed`.
- No published interface needs the person's approval beyond the spec's *Contracts touched*. That is the additive `[commands] bisect_check` key, shown by `sdlc.py config`, and it is read from the base branch only.

- IMPACT: minor — a host can newly set `[commands] bisect_check` to narrow a red train tip's bisect. A host that leaves it unset runs exactly what it runs today.

**Undone items**
- UNDONE: The reviewer and arbiter prompts (`plugins/factory/agents/*.md`) say "a landing round always runs `check`". It still holds for what covers a change, the tip's `check`, but a change under a bisected tip now holds `Scope: bisect` attempts in its own `build/land-<n>.gate.md`. A landing reviewer reading that record could take one for the landing's gate; a clause naming the bisect attempt would close that. Left out: the spec doesn't name the prompts, and each is pinned. → seed: Name the bisect attempt in the reviewer and arbiter prompts' "landing round runs check" clause
- UNDONE: `gate --land` with a full-scope reusable round gate, run by hand rather than by the train, runs `check` and never `bisect_check` (`_gate_step()`'s `found["scope"] != "full"` guard): the train reuses that gate itself, so it never names such a gate. Kept so both callers ask the same reuse rules first. → dropped: this is the intended behaviour. R4 gives the reuse rules priority, a hand run falls back to the safe `check`, and the train never reaches the case.
