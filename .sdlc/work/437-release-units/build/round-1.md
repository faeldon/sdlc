I've built release units, and the full gate passes: 6639 passed, 76 skipped. Ruff and `claude plugin validate --strict` are both clean, `sdlc.py drift` reports nothing, and the three acceptance checks pass. The work is left uncommitted.

One thing about test-first: the shell was blocked by machine slots when I started. So the config, membership and listing code (R1–R6) was written before its tests and never seen to fail. The status, publish and retro tests, and R3's publish refusal, did fail first, as expected, then passed.

**What was built** (plan.md updated, with an *As built* section for where the build departed from the plan):
1. **Config (R1, R3):** `[[release.unit]]` is read and checked, and each unit fills what it leaves out from `[release]`. With no units the repo is one implicit unit read from today's keys. `unit_problems()` holds the R3 rules, and each one is a `config` warning that `release` and `publish` also refuse on. `release_tag_patterns()` is the one source of each unit's tag pattern.
2. **Listing (R2, R4–R6, R12):** a change's units come from its landed diff, read through `_change_base()`. Each unit has its own version, tag boundary, `missing` hint, bump, due rule and shims. A bad `impact:` holds only its own units. Changes that touch no unit are listed under `untouched`. Without units, the JSON has exactly today's keys.
3. **Release (R8–R10):** every unit with something to release goes into one commit, `Release reader 1.1.0, writer 2.3.1`, with one tag each and its own notes. A changelog file several units share gets `<name> <version>` sections in config order. `--unit` releases one unit alone, and `--version` needs it. A failed step puts back every unit's files, and a failed tag step deletes the tags the run made.
4. **Status (R7):** one *Unreleased* line per unit, each change's units, a `releases nothing:` group, and *Release due* per unit.
5. **Publish (R11):** one step per unit's tag push and per unit's command. A unit tag the remote lacks may have only `Release …` commits after it.
6. **Retro (R13):** `_release_tags`, `retro_due` (major compared within a unit), `_release_of` and `_tag_times` read every unit's tags. I also taught retro to read `Release <name> <v>, …` commits as release commits, so they aren't counted as workarounds.
7. **Skills, docs and record (R14–R16):** both skills cover units, `READS_CONFIG` gains `release.unit`, and REFERENCE.md has a *Units* paragraph plus a config example. FEATURES.md and PROCESS.md are updated, `.sdlc/setup.json` is re-recorded, and `checks.md` holds the three sections the spec names.

**Tests:** `tests/test_release_units.py` (new) covers R1–R11 and R13, and `test_shims_are_due_per_unit` is appended to `tests/test_deprecations.py` for R12. Today's tests in `test_release.py` and `test_deprecations.py` are unedited and pass.

Two existing tests had to change once the gate ran:
- **`tests/test_nits.py`:** it checked that release and publish never contain the substring `nits`, which `units` and `unit_problems` contain. It now matches from the start of a word.
- **`tests/test_config_resolution.py`:** it pins the `release` section exactly, so it now includes the new `unit` key and the resolved `units`.

**Nothing left in `notes.md`.**

- DECISION: [default] A shim naming a unit that doesn't exist holds every unit, like a shim with no `unit`. Going ahead with that unless told otherwise.
  - OPTION: hold every unit — no unit is the one concerned, so nothing releases past a typo; one bad line stops every unit
  - OPTION: hold no unit, report only — the others keep releasing; the shim is due against nothing and can be forgotten
  - WHY: R12 says a shim with no unit blocks every unit, and a misnamed unit is the same case
- DECISION: [default] The implicit unit still lists its tags by glob alone; only a named unit's tags need its anchored pattern. Going ahead with that unless told otherwise.
  - OPTION: glob for the implicit unit — R2 stays exact, so a host's `v1.0.0-rc1` still counts as a release in retro
  - OPTION: anchored pattern for every unit — R13 taken literally; a repo without units would stop counting such tags
  - WHY: R2 says a repo without units sees no change
- DECISION: [default] `release` with units and no `--unit` lists the units it passes over, and why, under `held` in its output; it refuses only when no unit is left. Going ahead with that unless told otherwise.
  - OPTION: list them under `held` — one unit's bad impact never stops the others (R5), and the person still sees each unit left out
  - OPTION: refuse while any unit has a problem — nothing is skipped silently; one unit's typo blocks every release
  - WHY: R5 says another unit still releases
- FINDING: the approved `spec.md` opens with the spec-writer's own chat line ("I drafted the spec for the release-units change. Below are…") above its frontmatter-less title. It also ends with "Open questions — left for you" that are still in the file. I built to R8 as written: with no unit named, every unit with something to release goes out, not only the due ones. The intent's open question on that still stands unstruck.
- UNTESTABLE: none
- PERSON: in a scratch host with two units, run `/sdlc:release` and then `/sdlc:publish` to a local bare remote, and judge whether the question names each unit, version and tag clearly and the preview shows each unit's notes, the maintainer

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_release_units.py tests/test_release.py tests/test_deprecations.py tests/test_retro.py tests/test_skills.py tests/test_surface.py tests/test_feature_map.py tests/test_nits.py tests/test_config_resolution.py tests/test_windows.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 437
$ uv run --quiet --script scripts/sdlc.py accept 437
$ uv run --quiet --script scripts/sdlc.py drift
```
