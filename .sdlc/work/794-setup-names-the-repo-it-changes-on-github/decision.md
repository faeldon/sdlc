DECISION: READY

**Why:** Every requirement (R1–R11) is built and tested by the reviewers' account. All five round-2 reviewers pass. The one change kept from round 1 is fixed: `AttributeError` is back in `pull()`'s handler, and a new regression test covers it. The round-2 gate is `GATE: PASS`, and the builder reports the four `checks.md` sections and `factory.py check 794` passing on the final code. The write is bound to the repo the yes named by `--repo` and a name match, and it adds no new `allowed-tools` rule and no line in `SKILL.md`.

**Open items:**
- None. The only open notes are low-value nits about line width in `skills/setup/drafts.md` (lines 97–98, from the code, test and docs reviewers) and `docs/REFERENCE.md:708` (docs reviewer). The arbiter weighed all of them below the filing bar.

**Decisions to confirm:**
- None. `decisions.md` has no ledger lines, and there are no open defaults or blocking decisions.

**What the person should see at the landing:**
- SHOWN: Round 2's review notes say `drafts.md` Step 2 is about 142 columns wide and `REFERENCE.md:708` is at the edge of its neighbours' width — a formatting nit only, filed as `minor`.
- SHOWN: Round 2's builder report warns that the gate mirror's Actions budget runs out in about 0.6 days, before the month resets on 2027-01-01 — raising it by $5 would carry it there.

**A check only the person runs:**
- PERSON: In a real clone with GitHub access, the maintainer runs `sdlc.py pr-check --setup`. It writes nothing. `pr_defaults.auto_merge.repo` should be the repo they expect, and `offer` and `preview` should name it when the setting is off and they are an admin.
- PERSON: Optionally, in a scratch repo the maintainer owns with two GitHub remotes and auto-merge off, run `/sdlc:setup` through a `pr` answer. Step 5 should turn the setting on in the named repo alone, and Step 6 should name it. This changes a real GitHub setting. The tests (`fake_gh`) and `checks.md` already cover these steps without a person, so neither step stands in for a test the repo could run.

**For the person at ship:**
- Look first at `scripts/trackers/github.py` (`ALLOWS_QUERY`, `_allows()`, `allow_auto_merge(repo, timeout)`) and `cmd_allow_auto_merge()` in `scripts/sdlc.py`, which has the shape check, the name-match refusal and the required `--repo`. Then look at `scripts/land_change.py`'s offer and preview and `skills/setup/drafts.md`'s *The auto-merge clause*.
- Published interfaces touched, all within the approved spec's *Contracts touched*:
  - the tracker interface: `allow_auto_merge` changes signature, and `proposal(None)` gains a `repo` key;
  - the `pr-check --setup` shape gains `repo` and `preview`;
  - `allow-auto-merge` requires `--repo`.

- IMPACT: patch — setup's auto-merge clause now names the repo it changes and binds the write to it; no config key or template heading changed, and nothing anyone holding the previous release has to do differently.

There is no `notes.md` and no unticked `- [ ]` item, so no `- UNDONE:` lines. The prompt names no irreversible paths, so no `- RECOVER:` lines.
