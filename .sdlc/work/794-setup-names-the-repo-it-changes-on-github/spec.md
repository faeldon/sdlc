---
id: 794
slug: setup-names-the-repo-it-changes-on-github
kind: spec
created: 2026-12-31
updated: 2026-12-31
---

# 794 — Setup names the GitHub repo whose auto-merge it turns on, and says when it does · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-31-51, 2026-12-31-52

Facts checked in the code before designing:

- Every settings call the GitHub tracker makes names the repo as `{owner}/{repo}`, which `gh` fills in from the checkout's remotes each time it runs (`scripts/trackers/github.py`, `_allows()`'s comment and `allow_auto_merge()`'s PATCH).
- The offer is the fixed string `AUTO_MERGE_OFFER` in `scripts/land_change.py`, which says "the repo's settings".
- `cmd_allow_auto_merge()` in `scripts/sdlc.py` takes no argument.
- `review(repo, number, payload)` already writes to an explicit `repos/{repo}/…` path, so passing the name in has a precedent.
- `skills/setup/SKILL.md` is at exactly 150 lines, which `test_setup_s_skill_stays_under_its_budget` pins.

1. R1. The GitHub tracker's `proposal(None)` also gives `repo`: the `owner/name` of the repo whose settings it just read. It comes from GraphQL's `nameWithOwner`, read in the same query as the settings, so there is no extra call. It is None wherever the settings can't be read. `test_proposal_of_none_says_what_the_repo_allows` asserts the full dict with `repo` included, and `repo` None on both failure paths (the failed read and the signed-out one). It fails if the key is missing or if a second `gh` call appears.
2. R2. `pr-check --setup`'s `pr_defaults.auto_merge` gains `repo` and `preview`.
   - `offer` names the repo: `and turn on "Allow auto-merge" in <owner/name>'s settings on GitHub`.
   - `preview` is the text the yes options' preview carries. It says the setting changes at once on GitHub for the whole of `<owner/name>`, that git can't undo it, and where in that repo's settings it is turned off.
   - `offer` and `preview` are null together, under the same conditions as today's `offer`.
   - `test_pr_check_for_setup_says_what_a_pr_answer_brings` asserts `offer` against the named form and the fake's `owner/name` inside `preview`. It fails while the offer still says "the repo's".
3. R3. When GitHub says the setting is off and the account is an admin, but `repo` is None, `offer`, `preview` and `repo` are all null. `do` then names `AUTO_MERGE_WHERE` and says the repo's name couldn't be read. A new case in that test, with the fake's `nameWithOwner` withheld, fails if a clause is offered without a name.
4. R4. `sdlc.py allow-auto-merge` requires `--repo <owner/name>`.
   - Without it, argparse refuses and nothing calls `gh`.
   - With a value not shaped `owner/name`, it exits 1 with `why` and calls nothing. The owner is letters, digits and hyphens; the name is letters, digits, `.`, `_` and `-`, and is neither `.` nor `..`.
   - A new parametrized test (`a/b/c`, `../x`, `x`, empty) asserts no call is made at all.
5. R5. When the given name and the tracker's `proposal(None)` `repo` differ (compared case-insensitively, as `_remote_of()` compares), `allow-auto-merge` exits 1 and writes nothing. Its `why` names both repos and `AUTO_MERGE_WHERE`. This check runs before the already-on check, so a mismatch is never reported as `changed: false`. A new test sets the fake's `nameWithOwner` to a second repo and asserts no PATCH and both names in `why`.
6. R6. The write goes to the named repo. The tracker's method becomes `allow_auto_merge(repo, timeout)`, and its one PATCH is `repos/<repo>` with `allow_auto_merge=true`, never `repos/{owner}/{repo}`.
   - `test_allow_auto_merge_turns_the_setting_on_with_one_call` asserts that exact PATCH.
   - Every case of `test_allow_auto_merge_refuses` runs with `--repo` and still passes.
   - `tests/fake_gh.py` answers the named path and gives `nameWithOwner` in its GraphQL reply.
7. R7. In `skills/setup/drafts.md`, *The auto-merge clause* uses the script's words:
   - Step 4 puts `offer` into `<commit>`, and `auto_merge.preview` word for word into the yes options' `preview`, in place of the clause's own wording of what the preview says.
   - Step 5 runs `allow-auto-merge --repo <repo>`, with `pr_defaults`' `auto_merge.repo`.
   - Step 2's `pr_defaults` line says `turned on in <repo> with your yes`.

   This is a `checks.md` section, *The clause uses the script's words*. It greps `drafts.md` for `auto_merge.preview`, for `allow-auto-merge --repo`, and for the Step 2 wording, and greps it for the absence of "for the whole repo".
8. R8. Nit 2026-12-31-51: Step 5 of *The auto-merge clause* says, in one sentence, that the clause's write runs whenever the chosen yes carried `offer`, whether or not `setup-commit` ran. It still runs when Step 4's `--check` refused and the yes approved no commit. A refusal leaves the files, and any commit, as they are. This is a `checks.md` section, *Auto-merge without a commit*, which greps Step 5's bullet for that sentence as built. The sentence is said nowhere else: SKILL.md already sends Step 5's `allow-auto-merge` to `drafts.md`.
9. R9. Step 6 of the clause names the repo in what it says of auto-merge. Where no commit was made, it says the setting changed on GitHub while the files stay uncommitted. This is a `checks.md` section, *Step 6 names the repo*, which greps Step 6's bullet.
10. R10. `skills/setup/SKILL.md` takes no edit and gets no new `allowed-tools` rule. The existing `allow-auto-merge *` rule covers `--repo`. `test_setup_s_skill_stays_under_its_budget` and `test_only_setup_turns_auto_merge_on` pass unchanged, and fail if a line or a rule is added.
11. R11. The docs say what the code now does:
    - `docs/REFERENCE.md`'s pull request defaults paragraph quotes the clause with `<owner/name>` and says the write runs after the yes, with or without setup's commit.
    - `docs/CONTRIBUTING.md`'s tracker interface lists `repo` in `proposal(None)`'s shape and gives the method as `allow_auto_merge(repo, timeout)`, writing to that repo alone.

    This is a `checks.md` section, *The docs name the repo*, which greps both files for those words and greps for the absence of `allow_auto_merge(timeout)`.

## Design

**One reading names the repo and judges the offer.** `_allows()` already sends one GraphQL query for the repo's settings, with `gh` filling `{owner}` and `{repo}`. The query also asks for `nameWithOwner`, and the result carries it as `repo`. The name is therefore that of the exact repo whose `autoMergeAllowed: false` led to the offer, read in the same call. `proposal(None)`'s other keys are unchanged. The one other reader, `closing.py`'s, ignores the new key.

**`_pr_defaults()`** reads `allows["repo"]`. Its `offer` condition gains `and repo`. `offer` becomes `AUTO_MERGE_OFFER` formatted with the name. `preview` comes from a constant beside it, formatted the same way, saying:

- the setting changes on GitHub at once, for the whole of `<owner/name>`;
- git can't undo it;
- it is turned off in that repo's settings (`AUTO_MERGE_WHERE`'s place).

When the only thing missing is the name, `do` says so and names where a person turns the setting on. That keeps the intent's constraint that a clause with no name is never offered. `auto_merge` grows from `{allowed, role, offer, do}` to `{allowed, role, repo, offer, preview, do}`.

**`cmd_allow_auto_merge(root, repo)`** runs its steps in this order, and each refusal writes nothing:

1. The `archive.target` check, as today.
2. The shape check on `repo` (R4).
3. The settings read, as today.
4. The name match against the reading's `repo` (R5).
5. The already-on check, then the role check, as today.
6. `found.allow_auto_merge(repo, AUTO_MERGE_TIMEOUT)`.
7. The read-back, as today.

The role read (`gh repo view`) and the read-back resolve the repo the same way `_allows()` does, and step 4 has just shown that is the named one. The CLI gains `arg("--repo", required=True, help=...)`.

**The tracker's `allow_auto_merge(repo, timeout)`** PATCHes `repos/{repo}`, as `review()` writes to `repos/{repo}/…`. It still never reads `.sdlc/`. The name comes in as an argument, so core still never calls `gh`.

**`skills/setup/drafts.md`**, in *The auto-merge clause*:

- Step 4 replaces its own wording of the preview with `auto_merge.preview`.
- Step 5's command takes `--repo` and gains the R8 sentence.
- Step 6 names the repo and the no-commit case.
- Step 2's line names the repo.

The net change in prose is about one sentence, since the preview's wording moves into the script. `SKILL.md` is untouched: its line 113 already hands `allow-auto-merge` to `drafts.md`, and that file is where the case is settled.

**Edge cases.**

- A fork, or a clone with several GitHub remotes: the question names whatever `gh` resolves, and the write either goes there or is refused.
- `gh repo set-default` changed between the question and Step 5: R5 refuses, naming both repos.
- A setup that lands through its own pull request (`pull-request.md`): the setting changes at once, as REFERENCE.md already says. Only the named repo changes.
- No commit approved: R8.

## Contracts touched

- **A skill's WAIT step** (`.sdlc/SDLC.md`, *Always Tier 2*). What setup's yes approves becomes more exact: the clause names its target, and the write is bound to that target by `--repo`. It approves nothing new. There is still one WAIT and one question with the same answers, and nothing is written before the yes. `pr-check --setup` stays read-only and makes no extra call.
- **Narrow `allowed-tools`** and *An `allowed-tools` rule that lets a command that writes run without asking*. No rule is added. `allow-auto-merge` is still outside `READ_ONLY` and `ALLOW_RULES`, and setup alone runs it (`test_only_setup_turns_auto_merge_on`).
- **Trackers: `tracker()`.** Core renders and passes values, and the tracker alone calls `gh`. The name crosses as an argument, and the tracker reads no `.sdlc/`.
- **The tracker interface** (CONTRIBUTING.md, *Writing a tracker*). `allow_auto_merge` changes signature. It is optional and only the GitHub tracker has it. `proposal(None)` gains one key, which is additive. Neither is a config key or a template heading, so `drift`'s `breaking` and `RETIRED_KEYS` are not involved.
- **Writes before a WAIT, and writes with no WAIT.** Neither list grows. The one write is still behind setup's yes.
- **The scripts run on Windows.** No new subprocess, and the same `_gh()` path.
- **Nothing about a project.** The fake's `nameWithOwner` is a neutral `owner/name`, such as `acme/reopen-drafts`.
- **Design rule** (prescription). The added prose is the single R8 sentence, which settles a case that a fact can't, because it is a policy for the session to follow. The preview's wording moves out of the skill into the script, which is a subtraction of prescription.

No invariant needs to change.

## Alternatives rejected

- **Show the name only, and keep `allow-auto-merge` bare** (the intent's second open question). `gh` resolves `{owner}/{repo}` again at each call, so a default changed between the question and Step 5 would write to a repo the yes never named. Passing the name, and refusing a mismatch, is what makes the yes and the write the same.
- **Work the name out from the remotes ourselves** (`_named_repo()` over `git remote -v`). That would copy `gh`'s rules for choosing a remote (its set default, then its remote order), and could name one repo while `gh` writes to another. The name must be what `gh` resolves, so it is read through `gh`.
- **A separate `gh repo view --json nameWithOwner` call, or adding the field to `permission()`.** The first adds a call to `pr-check --setup`. The second changes a reading close uses for direct landings. The settings query is the reading the offer already rests on.
- **Pin every tracker call with `GH_REPO`, or `--repo`.** That would be a tracker-wide change for one setting, outside this intent.
- **Skip auto-merge when no commit was approved** (the intent's first open question, other answer). The person said yes to a clause that named the change, and the GitHub setting doesn't depend on the local commit. Skipping would leave an approved write undone, and Step 6 would have to send the person to the settings page by hand.
- **The subtraction: drop the clause, or refuse it on a checkout with more than one GitHub remote.** Dropping it undoes 782. Refusing on several remotes would take the offer from forks and multi-remote clones, which are exactly the people a named target protects, while naming the repo serves them.
- **Say the no-commit case in `SKILL.md`.** It sits at its 150-line budget, and the clause's steps all live in `drafts.md`, which is the "one place" the intent asks for.

## Verification

Commands the build and the landing run:

- `uv run --group dev pytest -q tests/test_pull_request.py -k "allow_auto_merge or pr_check_for_setup or first_setup_is_offered or proposal_of_none"`: all pass, including the new R3, R4 and R5 cases.
- `uv run --group dev pytest -q tests/test_skills.py -k "setup or auto_merge"`: all pass. The setup budget and the only-setup test pass unchanged (R10).
- `checks.md` through `accept`: each section (*The clause uses the script's words*, *Auto-merge without a commit*, *Step 6 names the repo*, *The docs name the repo*) exits 0.
- `./check.sh`: ruff, the format check, the static tests, the suite and `claude plugin validate --strict`, all green.

Checks only a person runs:

- In a real clone with GitHub access, run `uv run --quiet --script <path-to-clone>/scripts/sdlc.py pr-check --setup`. It reads GitHub and writes nothing. Healthy output shows `pr_defaults.auto_merge.repo` as the repo you expect, with `offer` and `preview` naming it when the setting is off and you are an admin.
- Optionally, in a scratch repo you own with two GitHub remotes and auto-merge off, run `/sdlc:setup` through a `pr` answer. Healthy: the question and the preview name the repo `gh` resolves, Step 5 turns the setting on there alone, and Step 6 names it. Repeating it with `setup-commit --check` refused should still turn the setting on, and Step 6 should say the files stay uncommitted. This changes a real GitHub setting, so it is the person's alone.
- `sdlc.py run-cases` for setup, if wanted. It is a paid run, and setup has no case for the clause today.

## Boundaries

- **Always:** the question and the preview name the repo whenever they offer the clause, and the write goes to that repo or doesn't happen.
- **Asks first:** nothing new. The clause rides setup's one yes, as it does today.
- **Never:**
  - a second question, or a line added to `SKILL.md`;
  - a new `allowed-tools` rule;
  - a write to a repo the yes didn't name;
  - any GitHub setting beyond *Allow auto-merge*;
  - an offer when the name can't be read.

