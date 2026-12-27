DECISION: READY

**Why:** Every requirement R1–R11 has a test or a `checks.md` check that fails without the change. The round-1 reviewers (code, test, security, behaviour, docs) all returned PASS. The first gate attempt failed on one stale wording test, which was fixed, and attempt 2 passed. The unseen-result rule is enforced in the script at `--begin` and again in `_land_readiness()`, so a skill that runs the steps in the wrong order still can't land a failure nobody saw. The AGENTS.md edit only narrows *Writes before a WAIT* (eleven becomes ten), and spec R10 calls that edit out.

I ran no tests or commands myself. I judged from the files and the reviewers' accounts. Neither of the builder's two person steps stands in for a test the repo could run. R4 and R6 each have a repo test, and the two paid runs only confirm them live.

**Open items**
- None are CHANGE items. The only nits are F1–F4 in `findings.md`; F2 is the security nit and is recorded, not blocking.

**Decisions to confirm**
- SETTLED: D1: Spec R6 and R7 leave a change out only for a result under cases that are due. `cases_unseen()` returns None for a stale note, and the reviewers' tests cover that edge case. A stale failure the question could never show would otherwise block the change for good.
- SETTLED: D2: Spec R6 asks that each change left out over its cases be named with its way on. The bring-up refusal text was not in scope, and `test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result` covers the new form.

**What the person should see at the landing**
- SHOWN: `unseen_cases()` (`landing.py` ~2935) matches result lines against the change's whole recorded block, not only the `Skills' cases` items — a Low, recorded as F2. It could only count a predictable result as seen if it appeared word for word elsewhere in the question the person read.
- SHOWN: For a change left out over its cases, the `eject` line repeats the way on (F1, cosmetic, in `train.py`).
- SHOWN: Both `checks.md` sections pass through `factory.py accept`.

**A check only the person runs**
- PERSON: Land a batch with skills' cases in scope through `/sdlc-factory:land`. Check that you're asked one question showing "to run after your yes". Check that the cases then run behind one harness prompt, and that a failing change shows in `--begin`'s `left_out` with its way on `/sdlc-factory:land <NNN>`. The maintainer runs it.
- PERSON: Land a far-behind change that has acceptance checks. Check that `--begin` lists it under `brought_up` and `accept`, that `factory.py accept` runs once, and that `train --run` reaches `close` without stopping at `commit`. The maintainer runs it.

**For the person at ship**
- Look first at `landing.py`: `accept_due()`, `unseen_cases()` and `_land_readiness()`. Then `train.py`'s `--begin` ordering, where the unseen check runs before `_bring_up_behind()`. Then the land `SKILL.md` Step 3 and `cases.md`.
- The AGENTS.md *Writes before a WAIT* edit, which narrows the list, was flagged in the spec's *Contracts touched* and R10.
- No published interface is newly touched beyond what that spec section names.

- IMPACT: patch — the landing's question and order of steps change, and no config key or template the plugin reads is renamed or dropped.

- UNDONE: When `train --begin` leaves out every change, a bring-up's refusal is said without its change's name or way on (`couldn't be brought up to date on main: …`), while a change left out over its skills' cases is said as `<NNN-slug>: <reason>: <way on>`; naming the change and way on for the bring-up too would make the two read alike. → nit: plugins/factory/scripts/train.py: name the change and way on in the all-left-out bring-up refusal {style S low}
