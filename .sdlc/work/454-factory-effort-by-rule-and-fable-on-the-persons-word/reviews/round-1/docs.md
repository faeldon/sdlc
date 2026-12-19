VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:66: "since 454 it also covers…" cites a change number in a user-facing doc, and the sentence is stuck on mid-clause. Say "the digest also covers each role's effort and the builder's Fable" with no number. {docs S low}
- NIT: AGENTS.md:454: the reflow leaves `` `Issue:` `` alone on a short line. This is cosmetic. {docs S low}

**Done well:** the factory README documents every new surface. These are the `[effort]` table and its keys, the `fable` command and its person-only refusals, `runs/session-start.jsonl`, `runs/fable.md`, and the new `costs.jsonl` fields. They also include the `child_env()` change (`CLAUDE_CODE_DISABLE_WORKFLOWS=1`, no `CLAUDE_CODE_EFFORT_LEVEL`), the base-branch-only list, and the autopilot refusal. The `build` SKILL.md describes `--model fable`, `yes, on Fable` and the `fable` call after the yes, and its `allowed-tools` has the new rule. AGENTS.md gains the autopilot "never starts a session on Fable" rule.

**Checks:**
- `fable` is a `@command`, not a `STEPS` entry, so the factory README's step table needs no new row.
- `EFFORT_DEFAULTS` in `factory.py` is `high` for spec-writer, security, sensitive-builder and fable, and `medium` for the rest. That matches the README.
- I did not run the README's examples or any command.

**Read:** the intent, the diffs of AGENTS.md, plugins/factory/README.md and the build SKILL.md, a grep of REFERENCE.md and CONTRIBUTING.md, and parts of `factory.py`. Nothing in REFERENCE.md, CONTRIBUTING.md or the top-level README.md mentions anything this diff changed. I did not read the later sections of `intent.md`, `spec.md` or `plan.md`.
