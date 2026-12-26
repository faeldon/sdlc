DECISION: ESCALATE

**Why:** R1–R17 are built and covered by tests. The last round is all PASS, and the gate is green. D1 is the person's call. It is a policy default that touches the spike skill's tool grant, and the build assumed the answer the ledger leaves open. The skill still has plain `Write` (SKILL.md line 7), so the assumed narrowing wasn't built. Security also found a Medium: `_spike_row()` writes raw `sdlc.py` output into `why`. That reaches a committed file in a public repo, and the open finding isn't one I'll let land unseen.

**Open items**
- Security reviewer, Medium: `_spike_row()` puts the last 200 characters of `sdlc.py branch-figures` output into `why`. It is still in the code (factory.py:14157).
- Code reviewer, nit: `_spike_row()` has the same `why` text. It is recorded in findings.md as F2.
- Security reviewer, nit: `state.json` is trusted for the branch and worktree. It is recorded in findings.md as F3.
- Security reviewer, nit: the test's no-path check skips `why`. It is recorded in findings.md as F4.
- Minor nits, not blocking: F1 (the `shown` hash docstring), F5 (a REFERENCE.md line wrap) and F6 (an AGENTS.md reflow).

**Decisions to confirm**
- ESCALATED: D1: the unscoped `Write` grant is a policy and permission-surface choice. It decides whether a prompt-injected session can write `.git/hooks/*` or a test file and run it through the no-prompt `spike --check`. The spec doesn't settle it, and no round answered it.
  - OPTION: narrow `Write` to `.sdlc/reports/spikes/**` (default) — this removes the Write-then-`--check` code-execution path. The cost is permission prompts for files the experiment writes in the worktree.
  - OPTION: keep plain `Write`, as `/sdlc-factory:build` has it — no prompts while experimenting. The risk is the same injection path.
  - WHY: the spike reads untrusted content (web pages, workflow output) while `Write` is granted. Only the findings file needs a no-prompt write.

**Other reasons to escalate**
- ESCALATED: look: plugins/factory/scripts/factory.py: `_spike_row()` `why` — it writes raw `sdlc.py` output, which can carry absolute paths and the user name. `open-seed` copies it into the committed `runs/spike.jsonl`, which reaches GitHub. That breaks R12's "no path". Accept it as built, file it in the register, or send it back for a fix to fixed words plus the exit code. The test at tests/test_factory_spike.py:561 would also need to check `why`.
  - RISK: medium: workspace paths and a username leak into a public repo's history.

**What the person should see at the landing**
- SHOWN: the gate record says its output went to the session that ran the check, so no reviewer saw a test count. The test reviewer ran 37 spike tests and they passed, and the behaviour reviewer ran `factory.py spike` end to end in a scratch repo — both without a person present.
- SHOWN: `spike --begin` is refused inside an agent session. That is R4 working as built, not a fault.
- SHOWN: figures are a lower bound. Turns before `EnterWorktree` and after `ExitWorktree` aren't counted, per the spec's Design section.

**A check only the person runs**
- PERSON: R13 — the maintainer runs one interactive spike, optionally with ultracode. They confirm the transcript entries carry `gitBranch: sdlc-spike/<id>` and the row has figures, including a workflow sub-agent's tokens. The transcripts' real shape can't be tested offline. The unit tests use recorded shapes.
- PERSON: R9, R10 — the maintainer ends one spike with "yes, append and clean up" and one with "no, throw them away". Afterwards they check the notes, worktree and branch. Tests cover both ends. This is the live dialog.
- PERSON: R16 — the maintainer builds a seed that had a spike. At close they check that `Sdlc-Spike` carries `seed=1`. The metrics tests cover the keys. This is the live run.

None of these stands in for a test the repo could run.

**For the person at ship**
- Look first at `plugins/factory/scripts/factory.py` (`cmd_spike()`, `_spike_end()`, `_spike_row()`), then `plugins/factory/skills/spike/SKILL.md`'s `allowed-tools`, then `scripts/metrics.py` (`branch_figures`, `spike`) and `scripts/closing.py`.
- The person approved the published interfaces at the spec: `Sdlc-Spike`'s new `seed*` keys, `sdlc.py branch-figures`, and AGENTS.md's eleventh write before a WAIT. Those are in the spec's *Contracts touched* and R16/R13.

- IMPACT: minor — a new optional factory skill, a new `sdlc.py branch-figures` command, and new `Sdlc-Spike` keys. Nothing existing changes meaning.

`notes.md` doesn't exist, so there are no undone items to dispose of.
