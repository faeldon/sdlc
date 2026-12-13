VERDICT: CHANGES

The hook and wrapper work, but under per-command holds a host's Bash permission rules stop applying to factory agents. I ran the real `claude` 2.1.346 through `agent_hold()` and `_claude()` in a scratch repo, with a local fake model endpoint, so nothing was paid.

| Host rule on `touch marker` | Without the hook | With the hook |
|---|---|---|
| `deny: Bash(touch:*)` in `bypassPermissions` | denied | **ran** |
| `allow: Bash(touch:*)` in `dontAsk` | ran | **refused** |

- CHANGE: plugins/factory/scripts/factory.py:7227: a host's `permissions.deny` rule no longer blocks a factory agent's command; with `deny: Bash(touch:*)`, `touch marker` is denied without the hook and runs with it, because the rules are matched against `uv run … command-run … -- 'touch marker'`
- CHANGE: plugins/factory/scripts/factory.py:7227: a host's `permissions.allow` rule no longer matches a factory agent's command; in `dontAsk`, `allow: Bash(touch:*)` lets `touch marker` run without the hook and refuses it with the hook, against the spec's Verification 1 (no permission refusal on a wrapped command under the base branch's `mode`)

- DECISION: [blocking] The rewrite in R4 makes Claude Code match Bash permission rules against the wrapper, not the agent's command. How should per-command holds keep the host's rules? Recommend falling back to the whole-session hold unless the rules provably can't matter.
  - OPTION: fall back whenever a settings source the session reads has any Bash permission rule, or `mode` isn't `bypassPermissions` or `auto` — rules bind as before and nothing is newly refused; hosts with rules don't get the feature (including a repo like this one, with allow rules), and every settings source, managed ones included, must be read correctly
  - OPTION: have the hook check the original command against the host's rules itself — keeps the feature for everyone; it means copying the harness's rule matching, which can drift and open the same hole
  - OPTION: ship as is and document that Bash rules don't apply to factory agents — no code; a host's deny rules silently stop protecting unattended runs
  - WHY: the intent keeps the old behaviour wherever the new one can't be relied on, and a silently dropped deny rule is worse than a slot held too long

## Notes

**What worked**
- On the real harness, the hook was applied from `--settings` on the argv, and the held command saw `SDLC_CPUS=1` and `SDLC_MACHINE_HELD=1`.
- The session's stream recorded each command as the agent wrote it, and there was no audit note.
- Running `command-hook` and then its rewritten command showed a hold with step `command` while it ran and none afterwards. Exit 3 and stderr passed through, the timeout was 420000, and the call id was logged.
- In the first driver scenario, the hold listing came back empty because my filename pattern was wrong. The second script reads the hold correctly.

**Limits of the test**
- I didn't test `auto` mode, the factory's default, because its classifier needs a real model. I infer that deny rules are bypassed there too, and that allow rules stop short-circuiting the classifier. Only `bypassPermissions` and `dontAsk` were run.
- The spec's "the session's permission mode still judges the call" holds for the mode, but the spec never considers permission rules.
- `plugins/factory/README.md:938` tells hosts that what bounds a misled builder is "its own permissions and sandbox". With this build, their Bash rules no longer do that.

**checks.md (read, not run)**
- "The feature map lists command-hook and command-run": I expect exit 0. `git diff` shows both entries in `docs/FEATURES.md` in the form the `grep` looks for.

**Gate**
- `build/round-1.gate.md` records PASS with `Scope: round`. I didn't rerun the suite.

**Not run**
- A paid factory build (the spec's Verification 1 to 4) is still the person's.

## Evidence

$ uv run --group dev python /tmp/b363.NCu46m/e2e.py "$PWD" /tmp/b363.NCu46m
$ uv run --group dev python /tmp/b363.NCu46m/cli.py "$PWD" /tmp/b363.NCu46m
$ git diff docs/FEATURES.md plugins/factory/README.md docs/REFERENCE.md
