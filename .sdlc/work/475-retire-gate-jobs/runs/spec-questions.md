
**Resolved from the code**

- *Does `gate_jobs` leave the slot functions?* No. They keep the parameter, fixed at 1 through
  `machine_of(slots)` and `_machine_at()`, so `factory_records.py` and bug 2026-12-19-31's code
  stay untouched (Design; Alternatives, first item).
- *A plain `unknown key gate_jobs`, or a warning of its own?* A warning of its own. The
  `unknown key` check reads only this checkout's file (`_load_config()`, the `data` loop), so it
  would miss a base branch's line and wouldn't name `[machine] slots`. `REMOVED_KEYS` drives the
  new warning and suppresses the `unknown key` one (R3).
- *The register entry says to remove `FACTORY_KEYS`, but the intent says keep it.* I followed the
  intent. `FACTORY_KEYS`' own comment says its entry outlives the factory's so drift can call the
  key `breaking` (R4).
- `test_factory_keys_match_the_factorys`' version clause can't hold before the release bumps
  `plugin.json`, so it is replaced (Contracts touched).

**Nits**

- Took 2026-12-19-34 ("Check for a gate park before `_gate_step()` removes `runs/parked.md`",
  cost S). Its path, `plugins/factory/scripts/factory.py`, is one this design edits. It is R7, a
  one-line call plus a twin of `drop_agent_park()` in `parking.py`.
- Left none of the offered nits.

**Left for the person**

- **The `until` drift shows after the release.** `FACTORY_KEYS["gate_jobs"]["until"]` stays
  `"1.16.0"`. After a 2.0.0 release, drift's detail would read "retired in 1.16.0: the plugin no
  longer reads it", naming a version that never shipped.
  - Leave it (my default): drift classifies the key correctly for any next version, and the text
    is a little off.
  - Set it to `"2.0.0"`: the text is exact, but only if the release really is 2.0.0. If it were
    cut lower, drift would wrongly call the key merely `deprecated`.
  - Reword `_factory_drift()`'s detail to "retired: the plugin no longer reads it": exact either
    way, but it touches core's drift text and its test.
- **`.sdlc/DIRECTION.md` line 108** mentions an autopilot run "with `gate_jobs = 1`". It's the
  retrospective's document, so I left it. The next retrospective can drop the words, or you can
  say to edit it here.
- **Release impact.** A host that set `gate_jobs` above 1 gets fewer fixed-weight gates at once
  from this release. The release is already major, but ship settles `impact:`, and this change's
  release note should name the removal.
