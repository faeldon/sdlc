DECISION: READY

**Why:** All five reviewers returned PASS in round 1. Every item in the intent is built and tested, and the builder broke each new test to show it can fail. The gate passed through `factory.py check 688`. There is no `decisions.md` and no `notes.md`, so no ledger line is open and nothing was carried forward. Neither remaining finding blocks the landing.

**Open items**
- None. F1 (`LINK_MAX` and `safe_link()` written twice, pinned by a test) and F2 (a README wording nit about autopilot) are both recorded as minor in `findings.md`.

**Decisions to confirm**
- None. There are no blocking decisions and no open defaults.

**What the person should see at the landing**
- SHOWN: `train.agent_refusal()` now refuses `--by person` and `--by auto` in any agent session, with or without `--way` — it replaces `way_refusal()`'s own check, so this is the main behaviour change. A guard that reads an environment variable can be unset by an agent's shell, the same as `asking_refusal()`.
- SHOWN: A check's own link is kept only if it starts with `https://`, has no whitespace or control character, and is at most 500 characters. The security review notes that up to 500 characters of text an outsider controls can still reach the patch builder's context. Restricting links to `github.com` would tighten that, and it was not built.
- SHOWN: Five train-beginning test modules now use the `as_the_person` fixture, one line per module. The intent suggested clearing the variable in each helper, but about 60 call sites begin a train.

**For the person at ship**
- Start with `plugins/factory/scripts/train.py` (`agent_refusal()` and `_train_begin()`), then `scripts/trackers/github.py` (`safe_link()`, `check_links()`), `scripts/closing.py` (`pr_check_links()`) and `landing._pr_red_attempt()`.
- The optional `check_links` field on a tracker's `proposal()` is a published interface. The intent's Approach names it and `docs/CONTRIBUTING.md` documents it as optional, so existing trackers work unchanged.

- IMPACT: patch — an agent's session can no longer begin a train as the person, and a red pull request now links each failing check. Nothing a host holds needs to change, and a host's own tracker works without the new field.
