---
id: 722
slug: posting-a-review-is-its-own-command-no-rule-allows
kind: spec
created: 2026-12-30
updated: 2026-12-30
---

# 722 — Posting a pull request review is a command of its own, which no skill rule allows · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. **R1.** `sdlc.py post-review <n> --key <key>` posts the review `review-pr --render <n>` showed under `key`, through `pull_review.review_post()` as it stands. It uses the same refusals (closed, pushed to, another base, auto-merge turned on, another login, a key the draft no longer renders to), the same `sdlc-reviews.json` record, the same check for the marker after a stopped send, and the same removal of the workspace. In `tests/test_pull_review.py`, `host.post()` calls `post-review`, and every existing posting test passes with nothing else changed: the payload GitHub's fake receives, the record and `already` all stay as they are.
2. **R2.** `post-review` with no `--key` prints JSON `refusals` naming `--key`, exits 1 and sends nothing. A number that isn't an integer (`post-review ../../x --key k`) is refused by argparse. `test_a_no_or_a_stale_key_posts_nothing` checks the first through the new command. `test_an_unclear_call_is_refused`, or a sibling test, gets a `post-review` case for the second.
3. **R3.** `review-pr` has no `--post` and no `--key`. After a real `--render`, `review-pr --post 12 --key <the key it printed>` exits 2, the fake `gh` gets no write, and `sdlc-reviews.json` doesn't exist. A new test, `test_the_old_post_flag_posts_nothing`, fails while the flag still posts. `cli_review_pr`'s check on "name one" covers the ref, `--render` and `--clear` only.
4. **R4.** No skill's `Bash(...)` rule matches `post-review`, in either plugin. A test parametrized over `SKILLS`, shaped like `test_no_skill_grants_the_stop`, runs `_rule_regex()` over each skill's rules against `<script> post-review 12 --key abc123` and against `<script> post-review`. It also asserts that `post-review` doesn't start with `review-pr`, so no `review-pr …` rule can ever match it. `post-review` is in `sdlc.COMMANDS`, and not in `READ_ONLY`, `ALLOW_RULES` or `ASK_RULES`. `test_the_allowlist_covers_only_subcommands_that_read` already checks the allow-rule part.
5. **R5.** In `skills/review-pr/SKILL.md`, the post is named only after the WAIT heading. It is written in prose, never in a bash block, literally as `` `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py post-review <n> --key <key>` ``, with a note that no rule of the skill grants it. Nothing before the WAIT names `post-review`, and `review-pr --post` appears nowhere. `allowed-tools` stays exactly the eight entries it has now, `review-pr *` included, and the WAIT's question, its answers and their order are unchanged. `test_review_pr_posts_only_after_its_wait` is updated to assert all of this. `test_every_command_a_skill_runs_has_a_rule` and `test_every_rule_is_for_a_command_the_skill_runs` still pass for the skill: reading, rendering and clearing stay in bash blocks under `review-pr *`, with no prompt.
6. **R6.** The skill's Step 4 says that the harness's own prompt comes after the skill's yes. A prompt the person refuses, or a `post-review` the harness denies, counts as the no: the skill runs `review-pr --clear <n>` and reports that nothing was posted. Check: `checks.md` section `## A refused post prompt is a no`, which greps Step 4 for `post-review` and for its line on a refused prompt.
7. **R7.** `docs/REFERENCE.md`'s section *Reviewing a teammate's pull request: `/sdlc:review-pr`* gives the one `ask` rule for `permissions.ask` in the person's settings: `Bash(uv run --quiet --script */scripts/sdlc.py post-review *)`. A new test reads that section and finds the rule. It asserts, through `_rule_regex()`, that the rule matches the skill's post command and none of the skill's `review-pr` read, render or clear commands. The test fails if the rule is missing, or if the command is renamed without the rule.
8. **R8.** The same section says which permission modes ask before the post: `default` and `acceptEdits` prompt, `dontAsk` denies it, `auto`'s classifier decides without asking, and `bypassPermissions` runs it. The `ask` rule above makes auto mode ask too, and an allow rule in the person's settings that covers every `sdlc.py` command covers this one too. It also drops "is never offered as a permission rule by setup" for `review-pr`, or keeps it true of both commands. Check: `checks.md` section `## REFERENCE says which modes ask`, which greps the section for `acceptEdits`, `dontAsk`, `bypassPermissions`, `auto` and `post-review`.
9. **R9.** `scripts/pull_review.py`'s docstring describes posting as `post-review <n> --key <key>`, and says `sdlc.py` calls its names from `cli_review_pr` and `cli_post_review`. `review_post()`'s docstring names the new command. `test_the_pull_review_docstring_holds_the_rules` asserts `post-review` in place of `--post`.
10. **R10.** No prose file names `review-pr --post`. `RETIRED_NAMES` in `tests/test_feature_map.py` gains `r"review-pr --post\b"`, and `test_no_file_names_a_retired_name` gains a fixture line for it, so it fails on any doc, skill or agent that still names the flag.
11. **R11.** `docs/PROCESS.md`'s `/sdlc:review-pr` node lists `post-review` among its calls. `docs/FEATURES.md`'s `/sdlc:review-pr` entry says Claude Code asks before the post, in the modes that ask. Check: `checks.md` section `## The maps name post-review`, which greps the node's `calls:` and the entry.

## Design

**The command.** `cli_post_review` is a new `@command("post-review", …)` in `scripts/sdlc.py`, next to `cli_review_pr`. It takes a positional `number` (`type=int`, `metavar="N"`) and `--key`. A missing key returns `_refused("post-review sends only the review review-pr --render showed: pass its --key")`, so the skill reads JSON as it does now. Otherwise it prints `pull_review.review_post(root, args.number, args.key)` as JSON and exits 1 on `refusals`, the same shape as `cli_review_pr`. `review_post()` keeps its body and its place in `pull_review.py`, since it is the module's named entry for posting, as `PULL_REVIEW_NAMES` already lists it. Its refusal "show it with --render first" becomes "show it with review-pr --render first".

`cli_review_pr` loses `--post` and `--key`. Its `exclusive()` group holds `--render` and `--clear`, its help line says `post-review posts it`, and its "name one" refusal names the three that are left. An old session that still calls `review-pr --post` gets argparse's exit 2 on an unrecognised argument, and nothing is posted. No shim stays behind, so `.sdlc/deprecations.toml` gets no entry.

**Why a command of its own.** A skill's `allowed-tools` can only grant. `Bash(… review-pr *)` has to stay, because reading takes a ref the person types. Claude Code matches `review-pr *` against every `review-pr` command line, so a flag on `review-pr` can never be left out of it. A name that doesn't begin with `review-pr` is outside that rule, and outside any `review-pr` rule written later. That is R4's check.

**The skill.** Steps 0–3 stay as they are. Step 4's "On a yes" names the command in an inline code span, not a bash block, so no rule is needed or granted. This is the precedent the factory build's `words.md` (`stop`) and the land skill's `cases.md` (`cases`) set. One sentence says the harness asks before it runs in the modes that ask. A refused or denied prompt is the no, and the skill runs the `--clear` block that's already there. The refusals the skill reports after a post are worded as now.

**Docs.**
- In `docs/REFERENCE.md`'s *Reviewing a teammate's pull request*, a short paragraph covers the post as its own command, which modes ask, and the `ask` rule line (R7, R8).
- `docs/PROCESS.md` and `docs/FEATURES.md` are updated as R11 says.
- `tests/test_pull_request.py`'s docstring at the `review()` test says `post-review` in place of `--post`.
- `tests/test_modules.py`'s comment above `PULL_REVIEW_NAMES` names `cli_post_review` as well.
- AGENTS.md and `docs/CONTRIBUTING.md` name no flag. I checked both: "only `/sdlc:review-pr` posts a review", and the tracker's `review()` as "the one call that reviews", are still true.

**Edge cases.**
- A rerun after a stopped send: the same `post-review` command finds the marker, unchanged.
- An "always allow" the person picks at the prompt: Claude Code writes an allow rule into their own settings. From then on the prompt is gone for them, by their choice. REFERENCE's paragraph says what such a rule does.
- `dontAsk`: the post is denied and the skill treats it as the no (R6). The person posts from a mode that asks.

**Boundaries.**
- Always: the skill's one question, worded by the script, `no` first; the key and its refusal; the once-only record; the payload as it is now.
- Asks first: Claude Code, before `post-review`, in the modes that prompt.
- Never: a rule for `post-review` in any skill, in `READ_ONLY`, `ALLOW_RULES` or `ASK_RULES`, or offered by setup; a second hook; any change to `/sdlc:bug`'s `upstream *` rule or `upstream --send`.

## Contracts touched

- **Narrow `allowed-tools`** (`tests/test_skills.py`). The rules check every command in a bash block, and every rule against the skill's commands. The post moves out of the bash blocks into prose, so it needs no rule. `review-pr *` is still used by the read, render and clear blocks. The rule set doesn't change, so neither test needs an exemption.
- **Every call to a script is literally `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py`.** The prose command is written that way (R5).
- **A skill's WAIT step** (Always Tier 2, `.sdlc/SDLC.md`). There is still exactly one WAIT heading. Its question, its answers in order (`no` first), the previews and what a yes approves are unchanged, and the post still comes only after it. The harness's prompt is a second guard after the yes. It approves nothing the yes hasn't seen, and a no there writes nothing but the `--clear` that a no already runs.
- **Writes before a WAIT.** None are added. The workspace is still `REVIEW_DIR`, as listed now.
- **Modules loaded by path / the line in `tests/test_modules.py`.** `cli_post_review` lives in `sdlc.py`, and `review_post()` stays in `pull_review.py` as its named entry. Both callers are named in the docstring (R9).
- **The plugin's one hook** (`test_sdlc_loads_nothing_from_plugins`). No hook is added.
- **Nothing public names the agent.** The posted body and the marker are unchanged.
- **The scripts run on Windows.** The new command adds no subprocess, file write or platform import.
- **`breaking`** (setup's drift). No config key or template heading changes, so neither `RETIRED_KEYS` nor `TEMPLATE_READS` gets an entry.

No invariant needs to change.

## Alternatives rejected

- **Narrower rules on `review-pr`** (`review-pr --render *`, `review-pr --clear *` and a rule for the read). Reading takes a free-form ref, so its rule has to be `review-pr *`, which matches `--post` again. A skill can't declare a `deny` or an `ask` to carve the post out.
- **A `PreToolUse` hook that asks before the post.** The intent's constraint keeps the update check as the plugin's one hook. A hook would also do what Claude Code's own permission check already does when no rule is given.
- **A key the session can't read** (shown only in the dialog's preview). The session has to pass the key to post, so it has to read it. The key guards against posting a changed draft, which it still does, and not against skipping the question.
- **The subtraction: no post at all**, with the person pasting the review into GitHub. It loses the comments on each line, the once-only record and the check that the pull request hasn't moved, which are what the skill is for. Moving the one call out from under the rule removes the gap at the cost of one prompt.
- **`review-pr-post`, or another name starting with `review-pr`.** Claude Code's ` *` boundary keeps `review-pr *` off it today. But a rule written later as `review-pr*`, or any flag family under that prefix, would match it. R4 asks for a name no `review-pr` rule can match.
- **Keeping `--post` as a shim that refuses and names `post-review`.** An old call already fails and posts nothing, and restarting the session loads the new text. A shim would need an entry in `.sdlc/deprecations.toml` and a release to retire it, for nothing that matters for safety. (This is the intent's recommendation, and it is still open to the person.)
- **Setup offering the `ask` rule, as it offers `ASK_RULES` for `new`.** It would add a setup question for a skill only repos that land through pull requests use. REFERENCE gives the line (open question, recommendation followed).
- **Doing the same to `/sdlc:bug`'s `upstream --send`.** The register entry asked for both to be decided together. The intent decided: that skill reads no stranger's text unless the person hands it over, and the script builds the issue from an allowlist. It stays out of scope.

## Verification

Unattended, by the factory or by hand:

```
./check.sh
uv run --group dev pytest -q tests/test_pull_review.py tests/test_skills.py tests/test_feature_map.py tests/test_modules.py tests/test_readiness.py tests/test_surface.py
```

When it's healthy, ruff, the format check, `pytest --static`, the full suite and `claude plugin validate --strict` all pass. In that run, `test_the_old_post_flag_posts_nothing`, the new no-skill-grants-`post-review` test and the REFERENCE rule test pass, and the `checks.md` sections exit 0 through `accept`.

The person's, after landing: every one posts a real review under their own login, which can't be deleted, so each runs on a throwaway pull request in a test repo that lands through pull requests.

- In `default` mode, run `/sdlc:review-pr <n>`, choose `yes, as a comment`, and see Claude Code's own prompt for `sdlc.py post-review` after the dialog. Refuse it, and see the workspace cleared and "nothing was posted". Run it again and allow it, and see the review posted once.
- Add the REFERENCE `ask` rule to `.claude/settings.local.json` and repeat in `auto` mode: the prompt appears.
- A session still holding the old skill text, if one is to hand: its `review-pr --post` exits 2, and nothing is posted.

