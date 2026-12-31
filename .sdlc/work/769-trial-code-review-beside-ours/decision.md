DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS`. Its one kept change was a cost fix, and `records()` now runs one `git log` and reads (`git show`) only the changes that ever held a trial record. The gate is green, and R19 and R20 are expected to pass by the behaviour reviewer's inference. There is no `notes.md`, so nothing is left undone. The two paid live runs are steps for the maintainer. No offline test could stand in for them, because they check the real `claude` flags and the trial's real spend.

**Open items:**
- None. The two round-2 NITs (a comment in `trial.py:97` and the `rework_usd` split at `trial.py:1006`) and the ragged wrap in `plugins/factory/README.md:1926` are minor. They are not in `notes.md`, so I carry no `UNDONE` line for them.

**Decisions to confirm:**
- CONFIRM: D1: The build exempts `git clone --local` in `test_the_factory_makes_no_network_git_call` so R6 can make its scratch copy. This loosens a guard, which is a policy call, so I don't settle it. The diff holds the edit, as D10 confirms, and `clone --local` never reaches the network. The landing's yes is enough.
- CONFIRM: D2: The build edits five shape and registry tests to add the new module, and loosens no rule beyond D1's. This is a scope call. The gate fails without these edits, and the landing's yes is enough.
- CONFIRM: D3: A change whose panel has no `code` reviewer is left out with `LEFT: no code reviewer`. R3 doesn't cover this case, so the report says why. The landing's yes is enough.
- CONFIRM: D4: `LEFT:` records also carry `IDENTITY:`, so R15 can tell earlier trials' left changes apart. The landing's yes is enough.
- CONFIRM: D5: Dropped changes are read from `Drop` merges and open worktrees only. A change dropped through a pull request isn't read, so its trial spend isn't counted. This repo lands directly, so it affects nothing here. It is a cost-accounting scope call, and the landing's yes is enough.
- CONFIRM: D6: The `ended: 30 counted` reason is reused once counted plus in-flight changes reach 30. It can read "30 counted" a little early. This is a limit and cost call, and the landing's yes is enough.
- CONFIRM: D7: The short build question gets one extra line about the trial's added runs and Opus use. This is a cost-disclosure call, and the landing's yes is enough.
- CONFIRM: D8: A round where neither reviewer finds anything gets no arbiter answer and is never counted, though its spend is summed. R14's literal wording is met. This moves when the trial ends and the denominator of the cost tie-break, so the person should see it.

**What the person should see at the landing:**
- SHOWN: D9 and D10 are findings, and D10 is the correct one. D1's `clone --local` test edit is in the diff, so D1 isn't stale. — D9's claim that it was missing is wrong.
- SHOWN: This repo's history holds no trial record yet, so `records()` makes 8 git calls and no `show` here. Before the fix it made 681 `show` calls, taking 3.81 s on every `start`. — it explains the cost fix.

**A check only the person runs:**
- PERSON: After landing, watch the first taken change's round 1 and confirm the following. The maintainer runs this, and it is paid.
  - `claude` accepts R6's flags.
  - `/code-review` runs after `code.md`.
  - `runs/trial-reply.md` and `runs/trial.diff` appear.
  - The arbiter's answers carry marks.
  - `factory.py trial` shows one counted change and its spend.
- PERSON: Once the trial ends, run `factory.py trial --sample` and have it judged blind in one approved session. Compare those marks and joins with the arbiter's before using the result. The maintainer runs this, and it is paid.

**For the person at ship:** Look first at `plugins/factory/scripts/trial.py`, in particular `records()`, `_ever_recorded()` and `change_figures()`. Then look at the `clone --local` exception in `tests/test_modules.py`. The change touches no published interface the person hasn't approved. `.sdlc/factory.toml` turns the trial on, and nothing acts on its result (R19).

- IMPACT: minor — the factory can newly run a code-review trial beside its own reviewers and report it with `factory.py trial`. Nothing existing changes for someone holding the previous release.
