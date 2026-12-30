VERDICT: PASS

## Notes

**Trust boundaries:** this change reads three untrusted things.
- **The remote's `ls-remote` output and fetched commits.** Git parses the tip from the protocol, so it is always a hex object id. It only ever goes into argument-list `_git` calls (never a shell) and into refusal text. The output is matched against the exact `refs/heads/<base>`, so a look-alike ref such as `refs/heads/a/refs/heads/main` can't stand in for the tip.
- **The commits a pull brings onto the base.** The real risk is tampering: a pull after the yes could change what close runs. `_commands_changed()` compares the deploy and cleanup commands before and after the pull, and refuses the close if either changed. In this repo, a pulled range that touches `RUNNING_CODE` is left for the person by `pull_base()`, and that becomes a refusal. So the close never hands itself (`_handoff()`) to code the yes didn't see. Release refuses any run whose pull moved the base. Both close the gap between what the yes saw and what runs.
- **The `[release] remote` and `[git] base` config values.** They go into git only as list arguments, after `remote get-url` has accepted the name. A name shaped like an option fails there, so it returns None and nothing runs.

**Other checks:**
- **`--check` stays read-only.** `landing_pull(check_only=True)` runs `ls-remote` alone: no fetch, no ref moves.
- **No forced or destructive git.** The only write is `pull_base()`'s fast-forward (`merge --ff-only`, under the main lock). The diverged refusal only shows `git reset --keep` as a hand command; it never runs it. Nothing is stashed, rebased or forced.
- **No prompts, bounded waits.** Remote reads go through `_ask_remote()`, with `GIT_TERMINAL_PROMPT=0`, stdin closed and `PULL_BASE_TIMEOUT`.
- **Release** reads the remote only when nothing else has refused, and only under `land = "local"` with no release in flight.
- **Close** reads the remote only for a shipped change that hasn't merged and that nothing else refuses. A rerun or a drop never touches the remote.
- **Landing record:** `build/land-1.md` reported that 685's function shared the name `_landing_refusals` with 682's, so 685's was silently overridden. In HEAD, 685's function is `_pull_refusals` (`closing.py:1611`) and 682's is still `_landing_refusals` (`closing.py:2981`). Each name now has one definition across `scripts/*.py`. The gate in `build/land-1.gate.md` passed on attempt 3.
- **Tests:** the new tests use local remotes. `test_a_github_remote_in_a_test_is_refused_at_once`, already on the base, pins that git in the suite refuses network transports.

**Info:**
- An unreadable remote's `why` holds git's stderr, which can include the remote URL. The existing `_remote_tip()` already does the same, and current git leaves passwords out of URLs in its error messages, so I found nothing new to exploit.
- The pull-change check covers deploy and cleanup, the only host commands close runs. Other base config the pull could change (`[git] push`, for example) is read from the config loaded before the pull. Those keys decide pushes the yes already covered, not commands, so I see no escalation.

**What I ran:** `git diff bdcaea3…HEAD` (code and docs), `git log` and `git status`. I read `intent.md`, `build/land-1.md`, `build/land-1.gate.md`, and the helpers `_ask_remote`, `_held_here` and `pull_base`. I grepped `scripts/` for duplicate function definitions. I didn't run the gate.
