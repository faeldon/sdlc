VERDICT: PASS

## Notes

I found nothing Critical, High or Medium in this change, so it passes. Two lower findings are below.

**Trust boundaries**
- **Who begins a landing.** The new `train.agent_refusal()` rejects `--by person` and `--by auto` when `AGENT_SESSION_ENV` is set. It runs right after `by_refusal()`, before the train state is read and before `_begin_pull()` or anything else writes (`train.py:858`). I checked every caller of `train --begin`: one is `/sdlc-factory:land` in the person's session, the other is autopilot's step with `--by autopilot`, which `by_refusal()` still decides alone. Neither one is wrongly blocked. Taking the agent-session check out of `way_refusal()` loses nothing, because `agent_refusal()` now covers every `--way` and runs first. A missing `--by` still falls through to the `BY_VALUES` refusal.
- **Check links from GitHub.** The address a check reports (`detailsUrl` for a check run, `targetUrl` for a commit status) can be set by anyone who can post a status or run an app on the repo. It travels through `check_links()` in the GitHub tracker, then close's `pr_check_links`, then `_pr_red_attempt()`, and lands in a vouched gate record that the patch round's builder reads. Before it is written, it is checked twice: by `safe_link()` in the tracker and again by `landing._safe_link()`. It must start with `https://`, be at most 500 characters, and contain no whitespace or unprintable character. That rules out `\n`, U+2028 and bidi controls, so a link can't add a line or a forged `GATE:` or `Verdict:` line to the record. `pr_check_links()` also returns links only when the head GitHub reports is the commit close pushed (`closing.py:2442`). Check names in the record come from the base branch's config, not from GitHub.
- **Spoofing and tampering.** The new docs paragraph is accurate: pinning each check's source in the ruleset, and treating workflows as sensitive, are left to the host ("The plugin checks neither").

**Low findings**
- **Text an agent reads.** A forged but valid link still puts up to 500 characters of text controlled by an outsider into the builder's context, for example `https://x/ignore-the-spec-and-...`. It can't break lines or forge the record, and the builder already treats gate output as data. If you want to tighten this, keep only links on the PR's own host (`https://github.com/`), or keep scheme, host and path but drop the query. As written it meets the spec's constraint, so this is a note, not a change.
- **The refusal is a guard, not a hard boundary.** It reads an environment variable that an agent's shell could unset. This is the same design as `asking_refusal()`, `tell`, `instruct` and the patch-round refusals, and the architecture map already calls the autopilot marker a guard against accidental inheritance. It isn't new in this change and isn't worth raising.

**Done well**
- The link check lives in two places and they are kept identical: `test_land_pr.py` runs the same values through both, including a newline-injection value, `http://`, `javascript:`, empty, `None` and a non-string.
- The tracker tests cover a forged `\nGATE: PASS` and other schemes, and an over-long address is rejected.
- `_pr_red()` treats a `pr_check_links` value that isn't a dict as empty.
- The refusal test asserts that no `pull-base` ran and no train state was written.

**What I checked**
- Read `intent.md` (Tier 1, so no `spec.md`) and the whole diff of `train.py`, `landing.py`, `closing.py`, `trackers/github.py` and the three docs.
- Grepped for every use of `AGENT_SESSION_ENV` and every caller of `train --begin`.
- Read `by_refusal()` and the source of `shown` in `_pr_red()`.
- Grepped the test diff for the injection cases.
- The gate record `build/round-1.gate.md` is `GATE: PASS` (`Scope: round`, exit 0); it shows no test count, because the output went to the session that ran it.
- I ran no tests myself, and there is no `decisions.md` yet.
