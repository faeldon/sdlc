DECISION: ESCALATE

**Why**

The build is sound by the reviewers' account: all five round 2 reviews pass, the gate is green, and the one kept finding (`ugrep --from` reading files outside the checkout) is fixed and tested. D1 is still yours to decide, because the intent's Approach names both `ug` and `ugrep` and the build admits only `ugrep`. That changes the approved scope and what may run unattended, so I may not settle it.

**Open items**

- None unresolved. The test reviewer's round 2 nit (no test refuses `grep --from=names.txt keep`) is recorded as minor in `findings.md` (F2).

**Decisions to confirm**

- ESCALATED: D1: The intent's Approach says to treat `ug` and `ugrep` as their own command, and the build leaves `ug` refused. The builder's reason is that `ug` loads a `.ugrep` config that can run a program, and the code and security reviewers agreed in round 1. It still narrows the approved scope and sets which programs run with no prompt, so only you can accept it.

**For the person at ship**

- **D1 first:** keeping `ugrep` only is the safer choice, and it matches the intent's "when in doubt, refuse" and its rule that the list never admits a command that writes or reads outside the checkout. A check that uses `ug` will still stop for you.
- **The diff:** in `plugins/factory/scripts/landing.py` (a sensitive path), look at `GREPS`, `UGREP_EXTENSION`, `GREP_REFUSED_LONG` and the `follows` line in `read_only_command()`.
- **One stricter behaviour:** `grep --from` is now refused as well as `ugrep --from`.
- **Limit of the evidence:** no `ugrep` binary is on the PATH. The code reviewer checked `--from` in round 1 against the ugrep 7.8.4 built into the `claude` binary. The security reviewer judged ugrep's other options in round 1 from its own knowledge of ugrep, and no one reports checking them all against its help.

**Release impact**

- IMPACT: patch — an overly strict refusal is relaxed, so a `ugrep` acceptance check no longer stops for the person, and nobody has to do anything differently for it.
