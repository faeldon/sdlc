VERDICT: PASS

## Notes

- NIT: plugins/factory/scripts/evidence.py:45: "A move with no reset line keeps it away" is stated without exception, and the next paragraph then gives one (a failed call's move inside the checkout). Adding "but for the one below" would stop a reader taking the first rule as complete. {docs S low}
- NIT: plugins/factory/scripts/evidence.py:50: "a relative one with no `..`, `~`, `-`, `$`, backtick" reads as banning `-` and `~` anywhere in the path. `_inside()` refuses them only as the leading character, so a folder such as `.sdlc/work/337-evidence-cwd-per-call` counts as inside. Say "no leading `~` or `-`". {docs S med}

**Done well**
- All three places R11 names are updated, and the spec's `grep -n "copied reply"` prints a line from each.
- The docstring describes the `cd` rule as D1 decided it (only a call that exited non-zero), not the broader R1 wording in the spec. It also says a failed move outside the checkout is read as before, which matches `_home_calls()` and the open default D2.
- `docs/REFERENCE.md`'s `by_cause` sentence names the new `copied` cause.
- `plugins/factory/README.md` adds both rules to its list and still leaves the detail to the docstring.

**Docs and commands read**
- I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for the evidence, mend, reask and `cd` wording, and found nothing this diff makes false. `AGENTS.md` already points to the `evidence.py` docstring for these rules, so it needs no new text.
- I also read the relevant parts of `plugins/factory/README.md` and the `evidence.py` docstring, and the change's `intent.md`, `spec.md`, `plan.md` and `decisions.md`.
- I ran `git status`, `git diff` and the greps above. I did not run the gate or any tests.
