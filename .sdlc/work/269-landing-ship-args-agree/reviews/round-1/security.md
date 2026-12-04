VERDICT: PASS

## Notes

**Trust boundaries the diff touches.** The one boundary here is between the factory's own code and the code a change under review carries in `scripts/`. Before this change, in the plugin's own repo, `main`'s `landing.py` called `sdlc.py ship` and `preflight` through `sdlc.py`'s own-script handoff. That handoff passed both commands to the change's worktree copy of `scripts/sdlc.py`, so code that hadn't landed answered the one step where the factory commits.

**STRIDE**
- **Tampering and elevation (closed by this change):**
  - Before: a change could edit `cmd_preflight` to drop a risk path or a signal from its JSON. `land_signals()` and `_land_readiness()` read that JSON, so the change could clear its own `by=auto` signals. It could also edit `cmd_ship` to skip its refusals.
  - After: with `pinned=True`, `ship` and `preflight` run from the factory's own version (`sdlc_path()`). This is a security gain beyond the argument mismatch the intent names.
- **Spoofing and tampering through the marker:**
  - `pinned` puts `SDLC_OWN_SCRIPT=factory` into the environment of the `sdlc.py` child process. Its only effect is that `_own_script()` returns None (`scripts/sdlc.py:6072`, any non-empty value), which can only stop a handoff, never start one.
  - The marker is set per call on a copied dict, never on `os.environ`. So the gate, host commands, agents and `close` never see it. Commands `ship` itself starts (git hooks and the like) inherit it, which only stops a nested handoff.
- **Repudiation, information disclosure, denial of service:** none here. There is no new output, logging or secret, and no new subprocess or shell. The fixed word `factory` is not input from anywhere.

**What I checked**
- **Every `_sdlc` call in `landing.py`:**
  - `preflight` and both `ship` calls are pinned.
  - `bugs`, `next-entry` and `config` are not in `OWN_SCRIPT_CMDS`, so they never hand off and need no pin.
  - `close` is unpinned, as R4 requires, so `_handoff()` to the merged script is unchanged. That is safe because by then the merged code is `main`'s.
- **Other callers of commands in `OWN_SCRIPT_CMDS`:**
  - `factory.py`'s `base`, `resolve` and `run-cases` and autopilot's calls stay unpinned, as the spec sets out.
  - `fresh`'s `base` and `resolve` run before review. A handoff there still lets the change's own code move its own branch, which is today's behaviour and not this diff's.
  - `run-cases` is paid and only a person runs it.
- **The stand-in fix in `tests/test_factory_decisions.py`** (`**kw`) is only a test seam.
- **Gate:** `build/round-1.gate.md` is green (`./check.sh`, exit 0). I didn't run it again.

**Done well**
- The fix only takes away a handoff and never adds a route to code that hasn't landed.
- `OWN_SCRIPT_ENV` is a pinned copy of `sdlc.py`'s name, not an import.
- The spec's rejected alternative, running the change's own `landing.py`, is turned down for exactly the security reason that matters: a change could weaken its own landing's checks.

- NIT: plugins/factory/README.md:103: the rewrapped line "The train stacks each change … given every change's" runs past the paragraph's wrap width {style S low}
- NIT: docs/CONTRIBUTING.md:68: the pin also closes a hole: before it, a change could edit its own `preflight`/`ship` and so ease its own landing's signals. Saying so would stop a later change from undoing the pin as only a convenience {docs S med}
