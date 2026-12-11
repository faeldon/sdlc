
**Questions I answered from the code:**
- **Which paths to probe?** Both. A fixed list (`PROBE_PATHS`: core's artifact names plus `factory_records.RECORD_PROBES`) is checked for setup and at ship. At ship, the plugin's files actually in the folder are checked too, filtered to the plugin's own names so a host's `.DS_Store` doesn't trip it. The fixed list catches records the landing writes after ship stages (`_amend_record()` in `landing.py`). The files on disk catch whatever the list doesn't name.
- **Problem or setup nudge in `config`/`vet`/`status`?** A problem (kind `ignored`), like `work.ignored`. `new` refuses on it, and a nudge in `status` is never a problem, so the status screen would otherwise point to a command that fails. It's reported only when `.sdlc/work/` itself isn't ignored, so the two never double up.
- **Does the landing check before ship, or refuse through ship?** Through ship. `_land_step()` already calls `sdlc.py ship` before committing and handles its refusal with `_land_refused()`. `landing.py` (sensitive) is left alone, and the rule lives in one place.

**Questions left for you:**
- **Should ship check the fixed list on every change, including a hand-built Tier 1 that holds no `runs/`?**
  - As drafted, yes: a change opened before this lands, in a host with a `runs/` rule, is refused at ship until the rule is narrowed. That is one edit, and the repo needs it anyway because `new` now refuses on it.
  - The other choice is to check the fixed list only when the folder holds a factory run, and check only the files on disk for a hand ship. That lets an old hand-built change ship unchanged, but adds a second rule to explain.
- **When `check-ignore` can't answer, ship refuses (R11).** Every reporting command stays silent, as `work_ignored()` does. If you'd rather ship go ahead with a warning in that case, R11 flips. The cost is that the loss this change prevents could happen again whenever git can't answer.
