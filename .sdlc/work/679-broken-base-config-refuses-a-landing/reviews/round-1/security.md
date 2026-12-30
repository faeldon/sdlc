VERDICT: PASS

## Notes

This change closes a fail-open path, and I found no Critical or High issue in it. Before the change, a base branch whose committed `.sdlc/config.toml` wouldn't parse made `_config_at()` return None. Close, release and the record commands read that None as `land = "local"`, so a repo set to `pr` would land locally. Now each of those routes refuses first.

**Trust boundary.** The only untrusted input is the committed config on the base branch. Anyone who can push it can already merge to that branch, so the `land` key protects a team's process, not a security boundary. Branch protection on the remote is what actually enforces landing through a pull request. With that threat model, the change is correct and stays on the safe side:
- **Close:** `closing._through_pr()` refuses before any write when the change hasn't landed and the base config won't parse. A change already proposed still returns through its pull request first, so the constraint holds.
- **Drop:** `cmd_drop` refuses up front, and the dropped kind in `_through_pr()` refuses as well.
- **Release, setup's commit, the register move and the retrospective's commit:** each adds the refusal unless a proposal is already in flight, so a rerun finishes its pull request. In `retro.py` the refusal is appended after `refusals` is reset in the `check_only` branch, so it isn't lost.
- **Publish:** on a broken config, `_tag_may_trail()` would read `local`, which only makes it stricter. Publish now also refuses when it is versioned, so it never answers from an unparsable config.
- **Factory:** `pr_refusals()` refuses before the question in `land-check`, before `train --begin` and in autopilot. `land --close`'s own `through_pr()` reads False on a broken config, but the close it calls refuses, so close is the final guard.
- **Error text:** the refusal includes the `TOMLDecodeError` message, which gives a line and column but none of the config's content. Nothing secret reaches the output.
- **No config at all:** this still reads as the defaults. `test_a_base_with_no_config_still_lands_locally` covers it.

**Low: two reads of the base use different refs.** In `closing._through_pr()`, `_land_unread()` reads `refs/heads/{trunk}`, but the `land` value two lines down is still read with `_config_at(main, trunk)`, unqualified. If a local tag has the same name as the base branch, git resolves the bare name to the tag. Then the check and the read could look at different commits, and a broken config on the tag could still read as `local`. The unqualified read was already there before this change, and only someone who can already merge could exploit it. Fix: read `_config_at(main, f"refs/heads/{trunk}")` there, as `_base_land()` already does. The factory's `_base_land()` reads the bare `base` name the same way.

- NIT: scripts/closing.py:2239: `_config_at(main, trunk)` reads the bare branch name while the new check beside it reads `refs/heads/{trunk}`, so a tag with the base branch's name splits the two; read `refs/heads/{trunk}` in both {robustness S med}

**Done well:** the refusal comes before every first write and names the base branch and the fix. Pull requests already proposed are left alone, and a missing config is still told apart from a broken one. Every changed command has a test.

**What I checked and ran:**
- Read `intent.md`, `decisions.md` (D1 is open; it moves the factory's warning to a refusal, a stricter choice I agree with) and the full diff.
- Read the round's gate record: `build/round-1.gate.md` is PASS, round scope.
- Checked every caller of `_base_land` and `pr_refusals`, and how `_resolve_trunk()` gets the base branch name.
- Ran the 10 new tests by name on one worker (`-k "unparsable or no_config_still_lands"`): all 10 passed.
