DECISION: READY

**Why:** Both bugs are fixed, and every reviewer returned PASS in round 1. The round gate passed on attempts 1 and 2, and the builder's full `factory.py check 622` passed on the remote mirror. The stage-line test now runs `set -e; true | false`, so it can't race. A gate-opened patch round now reads `the landing gate (<file> attempt <n>)` instead of `the person's words`. A new test pins that, and pins that a round with directions still names the person's words. The builder also showed each test fails when its fix is reverted. Nothing in the reviews points to a wrong spec.

**Open items:** None. The three reviewer nits (F1–F3) are all dispositioned `minor` in `findings.md`.

**Decisions to confirm:** None. There is no `decisions.md` and no open decision or default.

- SHOWN: The non-gate branches of `_patched_line()` (`the landing's <cause>` and `no recorded cause`) have no test — the code, test and docs reviewers each noted it as a low-value nit. `read_patch_ask()` only returns `gate` or `review` as a cause, so `review` is the only non-gate cause that can reach the fallback today.
- SHOWN: The builder says the gate's remote mirror has used up its GitHub Actions budget, so remote gates run locally until 2027-01-01 unless the budget is raised. This is the same billing stop as in the saved memory.

**For the person at ship:** Look first at `_patched_line()` in `plugins/factory/scripts/landing.py`, then at `tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person` and the one-line pipeline change in `tests/test_machine.py`. No published interface is touched: no trailer, record format or lifecycle table changes, and nothing parses the paragraph's text.

- IMPACT: patch — a landed commit's `Patched (patch-<k>):` paragraph now says truly what opened the round, and a flaky test no longer turns a gate red. Nothing a user of the plugin has to do changes.

**Undone items:** `notes.md` doesn't exist and the builder left nothing in it, so there are no `- [ ]` items to dispose of.
