DECISION: READY

**Why:** Round 1 is all `VERDICT: PASS`, and the gate record shows `GATE: PASS`. I read the reviews and the builder's report. I ran nothing. They cover R1–R11 and show a failing run for each test the repo can run. `review-pr` loses `--post`, and the new `post-review` command has no skill rule, so Claude Code's own prompt guards it. Nothing in the reviews suggests the spec was wrong. No Critical or High finding is open, and there is no `decisions.md` ledger and no open default.

The person's steps stand in for no repo test. R4 and R7 test rule matching directly. Only the harness's live prompt behaviour needs the person.

**Open items:**
- NIT (code reviewer): `tests/test_skills.py:559` ends `test_reference_gives_the_ask_rule_for_the_post` with an assertion that belongs to `test_review_pr_posts_only_after_its_wait`. It is minor and passes as is. `findings.md` records it as F1, disposition `minor`.
- NIT (docs reviewer): the REFERENCE `ask` rule isn't checked against Claude Code's matcher for `${CLAUDE_PLUGIN_ROOT}` paths. The live step below covers it. `findings.md` records it as F2, disposition `minor`.

**Decisions to confirm:** none. No blocking decision and no open default.

**Stacked-train acceptance checks:** none needs to compare against `"$SDLC_BASE"`. All three are positive greps for text this change adds, and they should fail when that text is reverted. A base comparison would add nothing. The risk is a rewrap, so I'd harden them with the whole-file `grep -qzE` form, but it isn't required to land.
- `## A refused post prompt is a no`: the two prose greps already use `-qzE` with `[[:space:]]+`. Only the first grep, `grep -qF 'sdlc.py post-review <n> --key <key>'`, is single-line. I'd rewrite it as `-qzE` with whitespace classes.
- `## REFERENCE says which modes ask`: `grep -A12 -F 'The post is a command of its own'` and the `-A12` window both depend on line breaks. A rewrap can fail it. I'd rewrite it as a whole-file `grep -qzE` with `[[:space:]]+`.
- `## The maps name post-review`: both greps are line-bound. They match one PROCESS node line and one FEATURES entry line, so another change's rewrap of either could fail them. I'd rewrite both as `-qzE` greps.

**What the person should see at the landing:**
- SHOWN: `review-pr --post` and `--key` are removed with no shim. An old session that still calls them gets argparse exit 2 and posts nothing. This is intentional, and the spec leaves it open to the person.
- SHOWN: the `ask` rule in REFERENCE is a manual opt-in for `permissions.ask`. Setup doesn't offer it. In `auto` mode the post is not asked about unless the person adds that rule.

**PERSON:**
- PERSON: after landing, on a throwaway pull request in a test repo that lands through pull requests, in `default` mode, refuse Claude Code's prompt for `post-review` and see nothing posted. Then allow it and see the review posted once. The maintainer runs this.
- PERSON: add the REFERENCE `ask` rule to `.claude/settings.local.json`, repeat in `auto` mode and see the prompt appear. This also confirms the rule matches the `${CLAUDE_PLUGIN_ROOT}` path. The maintainer runs this.

**For the person at ship:** look first at `scripts/sdlc.py`'s `cli_post_review` and `cli_review_pr`, then at `skills/review-pr/SKILL.md` Step 4, where the post is prose only, and at REFERENCE's *Reviewing a teammate's pull request* section. The change touches no published interface the person hasn't approved. The command rename is internal to the plugin's own skill.

- IMPACT: patch — the post still works as before, now behind Claude Code's own prompt. The removed `review-pr --post` flag was only ever called by the plugin's own skill.

**Undone items:** `notes.md` doesn't exist, so there are no unticked items.

No irreversible paths were named in the prompt, so no `RECOVER` lines.
