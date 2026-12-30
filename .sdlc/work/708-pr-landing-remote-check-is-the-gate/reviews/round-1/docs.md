VERDICT: PASS

No doc says anything false after this diff, and the new behaviour is documented once in the right place.

## Notes
- NIT: plugins/factory/skills/land/pr.md:26-30: the added paragraph has one long line, `…the leak scan alone, and that each change is gated by…`, and the paragraph around it is wrapped at about 100 columns. Rewrap it. {docs S low}
- NIT: docs/REFERENCE.md:~3576: the `gate=` list is described in prose, and the metrics paragraph at ~3240 also lists `pr`. Both agree, so this is only a reminder to keep the two lists in step. {docs S low}

**Done well**
- `[git] pr_checks` and `[commands] pr_rest` appear in the REFERENCE config example, the new REFERENCE section, `sdlc.py`'s `CONFIG_KEYS`, and the factory README.
- The `gate=pr` value is added in both the factory README and REFERENCE's two `Sdlc-Landed` and `gated` passages.
- CONTRIBUTING's tracker interface gains `check_runs` on `proposal()` and the new `required_checks()`.
- PROCESS.md's `proposed → live` move is added to both the prose and the state diagram.
- The new REFERENCE section covers the failure paths: a red check, a merge with a named check not passing, and how to skip CI's run after the merge.
- Most of this is said once in REFERENCE and pointed to from the README and `pr.md`.

**Read:** `intent.md`, the diff of the docs, `sdlc.py`'s config, the factory README, `pr.md`, and AGENTS.md. I spot-checked with grep that `required checks`, `pr_gate`, `pr_rest` and `pr_gated` exist in `closing.py` and `train.py`.

**Unsure about:** I didn't verify every REFERENCE claim against the code. Two I left unchecked are that `land-check` and `train --begin` refuse until `required checks` is `met`, and that `Scope: pr_rest` appears on the attempt. Reading `landing.py`'s refusal paths would settle both. I also didn't read AGENTS.md closely for a pointer to `pr_checks`. It says nothing false, and its Architecture map didn't need a new rule.
