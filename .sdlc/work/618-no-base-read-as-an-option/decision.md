DECISION: READY

**Why:** Every Outcome bullet is built and tested. All five reviewers returned PASS in round 1, and the round gate was green on both attempts. A refused `git.base` is never swapped for the detected one. `_spike_state()` reads only a full hex object id. The spike's resume and drop tests show git never receives an edited `base`. No decisions are open, and the findings left are low-value nits. Only the one `notes.md` item is still open.

**Open items:** None. All of the round-1 nits (`findings.md` F1–F4) are minor.

**Decisions to confirm:** None. There is no `decisions.md`.

- SHOWN: The factory's `_base_tip()` (`factory.py:1587`) still reads `git.base` straight from the TOML and quietly falls back to `main` on an invalid value. Core now refuses it. A factory build could start on `main` and be refused only at landing. The security reviewer judged it not exploitable, because `rev-parse --verify -q` rejects option-shaped values. It is worth seeing as an inconsistency between the two.
- SHOWN: `status` prints a doubled prefix, `git.base: git.base '…'`. The behaviour reviewer found it cosmetic. `config` prints it once.

- PERSON: None.

**For the person at ship:** Look first at `_resolve_trunk()`, `_base_name_refusal()` and `trunk_refusal()` in `scripts/sdlc.py`, then at `_spike_state()` in `factory.py`. Then check that each `trunk_refusal(..., base_source)` caller (`closing.py`, `retro.py`, `cmd_gate`, `unreleased`, `cmd_config`, `cli_status`) now passes the source. No published interface is touched beyond *The base branch: `git.base`*. `docs/REFERENCE.md` documents the new `refused: <why>` `base_source`, and the intent's Contracts section names that contract.

- IMPACT: patch — A `git.base` that was never workable (it starts with `-` or isn't a valid ref name) is now refused with a reason. Every valid base resolves as before.

- UNDONE: `/sdlc:setup` asks for `git.base` only when `git.base_source` is `unset` (`skills/setup/drafts.md`, Step 2). A refused base (`refused: <why>`) is now a `config` warning, but setup doesn't offer to fix it; it could ask then too. → seed: `/sdlc:setup` offers to fix a refused `git.base`
