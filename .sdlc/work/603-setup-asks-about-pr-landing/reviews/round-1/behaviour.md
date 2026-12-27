VERDICT: PASS

I read the diff, ran the end-to-end path and read each check against the files. I found nothing to change.

## Notes
I read `checks.md` and ran none of it. Each check looks for exact sentences in the setup skill files and docs, and I found every sentence.
- **Setup asks the landing question** (R8): I expect it to pass. `drafts.md` holds the `pr-check --setup` command, the question with `(local / pr)`, the `unknown (<its why>)` wording, the three fact lines and the "propose `recommend`" sentence.
- **A refused pr writes nothing** (R9): I expect it to pass. The three required sentences are in `drafts.md`.
- **Either answer is written** (R10): I expect it to pass. Step 3's config bullet has the `[git] land` sentence and the `[register] backend = "issues"` sentence.
- **No bare pr-check offer** (R11): I expect it to pass. `pr-check` appears once in `SKILL.md`, in the `allowed-tools` rule. The rule ends in `pr-check --setup *)'`, and Step 0's new sentence and Step 6's attribution-and-landing sentence are both there. `SKILL.md` is 149 lines, under the 150 limit.
- **The docs name the landing question** (R12): I expect it to pass. All six phrases are present in `REFERENCE.md`, `CONTRIBUTING.md`, `README.md` and `AGENTS.md`.

I didn't run the gate or the test suite. The gate record `build/round-1.gate.md` is PASS for the round check, from `./check.sh --round --remote`.

I didn't run the paid setup case or an interactive `/sdlc:setup`.

- **FINDING (the builder's decision D1):** one author filled the single 100-commit page inside the 90 days. A busy repo with one author therefore gets no recommendation, as the "capped" result below shows. This follows the spec as written (R3 and R4), so it isn't a defect in this change. It is a possible follow-up.

## Evidence
- **`readiness` on this repo:** `readiness` lists `{"name":"land","status":"missing","detail":"not chosen: setup asks whether changes land through pull requests"}` and `"complete": false`. This repo has `target = "github"` and no `land` line, so this is what the spec's Verification section expects (R1).
- **`pr-check --setup` on this repo:** it read GitHub live and wrote nothing.
  - **Facts:** `requires_pr` false, `protected` false, `organisation` true, `authors` 1, `capped` true, `why` empty, `base` main, `days` 90.
  - **Recommendation and assumptions:** `recommend` is null, with `recommend_why` "a full page of commits leaves the team's size unknown". `assumed` is `{}` because the config exists.
  - **Exit code:** it exited 1, as the spec says it should when a prerequisite is unmet (R5). The unmet line is the `base branch` check: local `main` has commits that `origin` lacks. That comes from this checkout's state and isn't a fault in the change.
  - **Recommendation rule:** with a capped count and no definite fact, the three-valued rule gives null (R4).
- **Skill and doc diffs:** `drafts.md` and `SKILL.md` match R8 to R11. Step 6 reports the attribution and landing answers, and the bare `pr-check` offer is gone.
- **`sdlc.py` diff:** `land_unchosen()` reads the config file as written, with no network. `readiness` adds the `land` item only on the GitHub target, and `setup_nudge()` returns its line when `land_unchosen(root) or drift_pending(...)`, matching R1 and R2.
