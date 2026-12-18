---
id: 437
slug: release-units
kind: spec
created: 2026-12-18
updated: 2026-12-18
---
I drafted the spec for the release-units change. Below are `spec.md` and the list of open questions.

# 437 — Release units, each with its own paths and version · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

New tests go in `tests/test_release_units.py` unless another file is named. Test data uses neutral unit names (`reader`, `writer`), never a project's.

1. **R1. Units are read and inherit.** `[[release.unit]]` tables are read into `release.unit`. Each unit may hold `name`, `paths`, `version_files`, `tag`, `changelog`, `after_bump`, `prepare` and `publish`. `load_config()` resolves them once into `cfg["release"]["units"]`. A unit that leaves out `tag`, `changelog`, `after_bump`, `prepare` or `publish` gets `[release]`'s value, so `tag = "{name}/v{version}"` can be written once. A unit key that isn't one of these, or that has the wrong type, is a warning naming the unit and the key. `test_units_are_read_and_inherit` fails if a unit's left-out `tag` doesn't come from `[release]`, or if an unknown unit key raises no warning.
2. **R2. A repo with no units sees no change.** With no `[[release.unit]]`, the repo is one implicit unit with no name that takes every landed change without reading a diff, using today's `version_files`, `tag`, `changelog`, `after_bump`, `prepare` and `publish`. `unreleased`'s JSON has exactly today's keys and no `units` or `untouched`. The release commit is still `Release X.Y.Z` with one tag `v{version}`. Checks:
   - `test_no_units_is_todays_release`, which compares the JSON's key set and the commit subject.
   - The `checks.md` section *Today's release tests stand*: `git diff <base> -- tests/test_release.py tests/test_deprecations.py` shows no line removed or changed.
3. **R3. Bad unit setups are refused.** Each case below is a `config` warning, so setup's `readiness` shows its `config` item as `warn`. Each one also makes `release` and `publish` refuse, naming the unit or units:
   - a unit with no `name`, or a name not matching `[A-Za-z0-9._-]+`, or a name used twice;
   - a unit with no `paths`, or no `version_files`;
   - two units naming the same version file;
   - a `tag` with no `{version}`, or with a placeholder other than `{version}` and `{name}`;
   - two units whose tag patterns could match one tag (R13's anchored pattern of each matches a tag the other renders);
   - `release.version_files` set beside units.

   Check: `test_bad_units_are_refused`, parametrised over each case. Each case asserts the warning, and the refusal from both `release --check` and `publish --check`.
4. **R4. A change's units come from its landed diff.** A landed change belongs to every unit whose `paths` name a path in its diff. `paths` follow `risk_paths()`'s rules: an entry ending in `/` covers everything under it, anything else is an fnmatch glob. The diff runs from `_change_base()` (the `Close` commit's `Sdlc-Base:`, else the intent's first parent) to the change's own commit. When no base is found, it is the change's own commit alone, as `retro._change_rows()` reads it. The same rule covers a change landed but not closed. No frontmatter is read. Check: `test_a_change_belongs_to_the_units_its_diff_touches`, with a change touching `reader/` only, one touching both, and one closed with no `Sdlc-Base:` line.
5. **R5. Each unit has its own boundary, bump, due rule and problems.**
   - A unit's version comes from its own `version_files` (`read_versions()`), and its boundary is its own tag.
   - Its changes are those landed after that tag that belong to it. Its bump is `next_version()` over their impacts, and its due rule is `release_due()` with `[release]`'s `due_after_changes` and `due_after_days`.
   - A unit whose current version has no tag gets its own `missing` hint, with the same rule as today (the last commit that changed *its* version files, else the adoption commit).
   - A change with a bad `impact:` is a problem only for the units it belongs to. Another unit still releases.

   Check: `test_each_unit_bumps_from_its_own_changes` and `test_a_bad_impact_blocks_only_its_units`.
6. **R6. A change that touches no unit is named, never dropped.** It is listed in `unreleased`'s `untouched`, counted from the oldest unit boundary, and blocks nothing, a bad impact included. Check: `test_a_change_touching_no_unit_is_listed`.
7. **R7. `status` shows each unit.** Under *Unreleased*, each unit gets a line:
   - normally: its name, `since <tag> → <next> (<bump>)`, then `/sdlc:release <name>` when due, else `_not_due()`'s tail;
   - instead of that, when the unit has a missing tag, problems, or nothing to release: what's wrong.

   Each change lists the units it belongs to. Changes that touch no unit come under `releases nothing:`. Check: `test_status_names_each_unit`, on `print_status()`'s output.
8. **R8. `release` with no unit makes every unit with something to release, in one commit.** Every unit with a bump is released, each in its own step:
   - Its version files are bumped.
   - Its changelog gets its own section from its own notes. In a changelog file two units share, `{{version}}` renders as `<name> <version>`, and each unit's section goes after the marker in config order.
   - Its `after_bump` and `prepare` run with its own `{version}`, `{tag}` and `{name}`. One inherited from `[release]` runs once per unit.
   - It gets one annotated tag, whose message is its own notes.

   All of it lands in one commit, `Release <name> <v>, <name> <v>`. The report gives `units` (name, version, next, bump, tag, files). Its `undo` deletes every tag and resets the commit once. Check: `test_release_makes_every_unit_in_one_commit`.
9. **R9. `release --unit <name>` releases that unit alone.** In a repo with units:
   - `--version` is refused without `--unit`;
   - an unknown unit is refused;
   - `--unit` is refused in a repo with no units.

   Check: `test_release_one_unit` and `test_unit_flags_are_refused`.
10. **R10. A release commit holds only what release changed.** The commit holds each released unit's version files and changelog, and the tracked files their `after_bump` changed. `_release_refusals()` is unchanged. A failed step in any unit puts back every unit's files and leaves no tag. Check: `test_a_failed_unit_step_leaves_main_as_it_was`, with the second unit's `after_bump` exiting 1.
11. **R11. Pushes and publish cover every unit.** With `git.push` naming `release`, the base branch and then each new tag are pushed through `closing._push()`, never forced. `publish` does the following, each step skipped when already done:
    - pushes the base branch and each unit's current tag that the remote lacks;
    - runs each unit's `publish` that isn't noted `published` on its tag;
    - fetches and pushes the notes as today;
    - refuses a unit tag the remote lacks while the base branch holds a commit after it whose subject doesn't start `Release `.

    Check: `test_publish_pushes_each_unit` and `test_publish_refuses_a_unit_tag_left_behind`, both against a bare-repo remote.
12. **R12. Each shim names its unit.** `SHIM_KEYS` gains `unit`. In a repo with units, these are problems `release` names, and they block only the units concerned (a shim with no unit blocks every unit):
    - a shim with no `unit`;
    - a shim naming a unit that doesn't exist.

    In a repo without units, a shim with `unit` is a problem. `shims_due()` runs per unit, against that unit's version and next. Check: `test_shims_are_due_per_unit` in `tests/test_deprecations.py`, a new test beside today's, which stay unedited (R2).
13. **R13. Retro reads every unit's tags.** One helper, `release_tag_patterns(cfg)`, gives each unit's glob and its anchored regex (`{name}` filled in, `{version}` as `\d+\.\d+\.\d+`). These readers use it:
    - `_release_tags()`, which keeps only the tags the regex matches;
    - `retro_due()`, whose major rule compares a tag with the previous tag *of the same unit*;
    - `retro._release_of()`, which takes the first tag of a unit the change belongs to;
    - `retro._tag_times()`.

    Check: `test_retro_reads_unit_tags`, which fails if a units repo counts zero releases, or if `reader/v1.0.0` after `writer/v2.3.0` reads as a major release.
14. **R14. The release and publish skills cover units.**
    - Release's argument hint becomes `[<unit>] [X.Y.Z]`, and its one WAIT question names each unit, its next version and its tag.
    - With several units, release's middle answer becomes `release one unit alone`.
    - Publish's one WAIT names each tag and each command.
    - `READS_CONFIG` gains `release.unit` for `sdlc:release` and `sdlc:publish`.

    Check: `tests/test_skills.py` (READS_CONFIG, one WAIT, dialog and preview), `test_every_key_has_a_reader` in `tests/test_surface.py`, and the `checks.md` section *The release question names each unit*, which greps release's Step 2 for `<unit>` and `<tag>`.
15. **R15. The docs say how units work.**
    - `docs/REFERENCE.md`'s *Releases* gains a *Units* paragraph: the keys, inheritance, membership from the diff, the refusals, the shared changelog, and the shims' `unit`.
    - Its config example shows a `[[release.unit]]`.
    - `docs/FEATURES.md` and `docs/PROCESS.md` map the new key.

    Check: `tests/test_feature_map.py`, and the `checks.md` section *Units are documented*, which greps REFERENCE.md for `[[release.unit]]`, `{name}` and `unit =`.
16. **R16. The gate passes with no drift.** The change runs `scripts/sdlc.py record` from its own checkout, so `.sdlc/setup.json` lists `release.unit`. `./check.sh` passes, and `sdlc.py drift` reports nothing here. Check: the gate, including its existing drift test.
17. **R17. The new code works on Windows.** Every new `subprocess.run` names `encoding="utf-8"`, paths compared with git's output are `as_posix()`, and every new test that needs no shebang fake is marked `portable`. Check: `tests/test_windows.py`, and CI's Windows job on the portable tests.

## Design

**Config: one reading, resolved once.**
- `CONFIG_KEYS["release"]` gains `"unit": []`.
- `_apply_config()` gets a branch for `release.unit`: a list of tables, each table's keys checked against `UNIT_KEYS`. Strings and lists of strings use the same rules as today's keys.
- `_resolve_docs()` (renamed in purpose only, or a sibling `_resolve_release()` it calls) writes `cfg["release"]["units"]`, the same way it writes `git.base_source`. That gives each named unit with every key filled from `[release]` where the unit left it out. With no units, it gives one implicit unit `{"name": None, "paths": None, ...today's keys}`. `paths: None` means "every change, no diff read", so a repo without units makes no new git calls.
- `unit_problems(cfg)` holds the R3 rules. Its messages become `load_config()` warnings, and `unreleased()` takes them in as problems for every unit. The R3 overlap check renders, for each unit, a tag at two sample versions (`0.0.0` and `10.20.30`) and tries every other unit's anchored regex on them.

**Tags.** `_release_tag(unit, version)` formats `{version}` and `{name}`. The implicit unit refuses `{name}`, as today's `release.tag may hold only {version}` does. `release_tag_patterns(cfg)` is the one source of each unit's glob and regex. `_release_tags()` lists with each glob and keeps a tag only when its unit's regex matches, so `v*` never takes `v-reader-…`. Each tag row gains `unit`. `_host_command()` gains a `name` argument, which fills `{name}` for a named unit only.

**Which changes belong to which unit.**
- `unreleased()` walks history once. It calls `closed_changes()` from the oldest unit boundary: the unit tag that is an ancestor of all the others (`merge-base --is-ancestor`). If any unit has no tag, the walk covers that unit's whole history, so the oldest boundary is none and `missing` already refuses that unit.
- For each change, `change_paths(home, rec)` diffs `_change_base(home, name, sha, close_sha)` to `sha`, by name only, `-z`. With no base, it is `diff-tree` of `sha` alone, the fallback `retro._change_rows()` already uses.
- The implicit unit skips `change_paths()`. Each named unit filters with `risk_paths(paths, unit["paths"])`, then drops the changes its own tag already holds (`merge-base --is-ancestor <close_sha> <tag>`).
- `rec["units"]` records the names, and `untouched` is the changes with none.

**Per unit.** Each unit's entry runs today's body of `unreleased()` against the unit: `version`, `tag`, `since`, `missing`, `changes`, `problems`, `bump`, `next`, `nothing`, `due` and `deprecations`. `read_versions()` and the `missing` hint take the unit's `version_files` in place of `cfg["release"]["version_files"]`. A change's problems go to each unit it belongs to. With no units, `unreleased()` returns the implicit unit's entry flattened as today's dict: the same keys, and no `units` or `untouched`. With units, the top level holds `units`, `untouched`, `changes` (the whole walk) and `open`, and leaves today's per-version keys null. `release_due()` and `next_version()` stay as they are and are called once per unit.

**Release.** `cmd_release(root, check_only, version, metrics, unit=None)` picks the units: the named one, else every unit with a `next`. Refusals are collected per unit, prefixed with the unit's name, before anything is written. Then today's steps run, with these differences:
- **`bump`:** loops over every picked unit's files.
- **`changelog`:** writes each unit's section in config order. Each is rendered by `changelog_section()`, with `version` passed as `f"{name} {next}"` when another picked or configured unit names the same changelog file. No template edit.
- **`after_bump` and `prepare`:** run once per unit, each with its own values. `report["files"]` grows as today.
- **`commit`:** one commit. Its subject is `Release {next}` for the implicit unit, else `Release ` followed by `name next` pairs joined by `, `. Its body is each unit's notes under a `name next:` line.
- **`tag`:** one annotated tag per unit, carrying its own notes.
- **`note`:** per tag.

`restore()` already puts back every file in `report["files"]` and so covers every unit. A failed tag step deletes the tags this run made before it reports. The push loop pushes `refs/heads/<trunk>`, then each new tag.

**Publish.** For each unit with a version:
- its current tag, `prepared` note and command;
- one step per unit's tag push, `push tag <tag>`;
- one step per unit's command, `publish command <name>`.

The implicit unit keeps today's step names, `push tag` and `publish command`, so `will_run` reads the same. The rule for a base branch moved past an unpushed tag stays today's for the implicit unit. For a named unit it allows commits whose subject starts `Release `, since releasing another unit puts one there.

**Shims.** `deprecations()` accepts `unit`. `unreleased()` checks each shim against the configured units, as R12 says. Each unit's `shims_due()` sees only its own shims.

**Retro.** `retro.py` reads tags only through `sdlc.release_tag_patterns()` and `sdlc._release_tags()`, as it is bound to `sdlc`'s globals today. `_release_of()` takes the change's units through `sdlc.change_paths()`, but only in a repo with units, so a repo without units pays nothing new.

**Skills.**
- **Release.** Step 0 reads `units` when present. Step 1 shows each unit's plan, the changes that touch no unit, and the shims. Step 2's question keeps one literal form. With units, its head becomes `Release <unit> <next> (tag <tag>)[, <unit> <next> (tag <tag>)…]: set them in <files>, commit "<subject>" with these notes, and tag each?`. Its answers are `(yes / release one unit alone / no)` with several units, and `(yes / release as another version / no)` with one. Step 3 passes `--unit <name>` when one was named.
- **Publish.** Its question names each tag and each command.

Both `allowed-tools` rules already end in ` *`, so no rule changes.

## Contracts touched

- **`_release_refusals()` keeps the release commit to release's files** (AGENTS.md, *Releasing*). It is untouched. The commit still stages only `report["files"]`, now the union over the picked units, plus what their `after_bump` changed. R10's test covers a failure in the second unit.
- **Only the named steps push** (`test_only_the_named_steps_push`). Every push, each tag included, still goes through `closing._push()`. It is never forced, and it runs only when `_push_plan()` says `release`, or inside `cmd_publish`. No skill gains a push.
- **Never write `main` into a git call.** Every new git call takes `trunk` from `cfg["git"]["base"]`.
- **A skill's WAIT step** (SDLC.md, *Always Tier 2*). Release and publish each keep exactly one WAIT and one literal question, asked in a dialog with the release's notes, files and tags as the yes options' preview. With units, the question approves several units at once, which is the change in what it approves. It is why this is Tier 2, and the person sees each unit named before any yes.
- **The meaning of a key a host already has.** With no units, `release.tag`, `changelog`, `after_bump`, `prepare`, `publish`, `version_files` and the shim keys mean exactly what they mean today (R2). With units, the first five also become defaults a unit inherits, and `version_files` beside units is refused, not silently read. `RETIRED_KEYS` and `TEMPLATE_READS` are untouched: nothing is renamed or dropped, and no template heading is read.
- **Setup drift** (AGENTS.md, *Setup*). The new key `release.unit` appears once in every host's `drift` report as class `new`, as every added key does. It is neither `breaking` nor `refresh`. This repo's `.sdlc/setup.json` is re-recorded (R16).
- **One shape for the shipped docs.** `templates/changelog.md` is not edited. A shared changelog names its unit through `{{version}}`.
- **Modules loaded by path.** `retro.py` reaches the new helpers as `sdlc.<name>`, never by import.
- **The scripts run on Windows.** See R17.
- **Nothing about a project.** Test data and doc examples use `reader` and `writer`.
- **Release, publish and measuring never read the register.** They still don't: a change's units come from git alone.

No invariant needs to change.

## Alternatives rejected

- **A `units:` line in each intent's frontmatter.** The intent's Constraints rule it out. It would also go stale: a change's units are what it touched once landed, and history already holds that.
- **Units from the paths the change's folder snapshot lists.** The diff is the copy that counts, and `_change_base()` already finds it for retro's numstat.
- **Replacing the single version with a one-unit list in every host's config (the subtraction).** It would make every host migrate a key, or carry `RETIRED_KEYS` entries and a breaking drift. The implicit unit gives the same single code path without touching a host's file.
- **One release commit per unit.** It would need several questions or several commits under one yes, and it splits what the person approved as one release. The intent asks for one commit.
- **A `{{unit}}` placeholder in `templates/changelog.md`.** `templates/` is `[review] irreversible`, and every host with an override would get a drift `refresh`. Rendering `<name> <version>` into `{{version}}`, and only in a shared file, gets the same heading with no template edit.
- **Reading each unit's tags with the glob alone.** `v*` matches `v-reader-1.0.0`, which is the overlap R3 refuses. Only the anchored regex tells whose tag it is.
- **A per-unit impact (`impact: {reader: minor}`).** It is left for later, as the seed says. Each landed change's one `impact:` applies to every unit it touches.
- **Setup refusing to finish over a bad unit.** Setup never stops on a config warning, since it is where the person fixes one. The warning shows in `readiness`, and `release` and `publish` do the refusing.

## Verification

- `./check.sh` ends green: ruff, the format check, pytest with the new `tests/test_release_units.py` and the R12 test, and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_release_units.py tests/test_release.py tests/test_deprecations.py tests/test_retro.py` passes, with `tests/test_release.py` and `tests/test_deprecations.py`'s existing tests unedited (`checks.md`, *Today's release tests stand*).
- `uv run --quiet --script scripts/sdlc.py drift` from the change's checkout prints an empty `breaking`, `refresh` and `report`.
- `uv run --quiet --script scripts/sdlc.py unreleased` in this repo, which has no units, prints the same keys as on the base branch, and no `units`.
- **The person's:** in a scratch host with two units, run `/sdlc:release`, then `/sdlc:publish` to a local bare remote. The question should name each unit, its version and its tag, and the preview should show each unit's notes. The person judges whether the wording reads clearly.

Open questions — resolved:
- **Is a change's unit set read from its landed diff or its folder's snapshot?** The landed diff, from `_change_base()` (`scripts/sdlc.py`, `_change_base`) to the change's own commit, with retro's fallback of the change's own commit alone (`scripts/retro.py`, `_change_rows`). That diff already exists in history and needs no new record.
- **Should an intent override the impact per unit?** Not now. The seed defers it ("a per-unit override can come later"), and the Constraints forbid new frontmatter.
- **Where does a unit's section go when several units share a changelog?** Each unit gets its own section after the marker, in config order, and `{{version}}` renders as `<name> <version>` only in a shared file. The template is unchanged.
- **Nits:** the prompt offered none, and the intent names none. The `Nits taken in:` line says none.

Open questions — left for you:
- **Does `/sdlc:release` with no argument release every *due* unit, or every unit with something to release?** The Outcome says "every due unit". The draft releases every unit with a bump (R8), because today `due` only drives the nudge and a person may release whenever they choose. Releasing only due units would turn the nudge into a gate, and a unit with one patch could then never be released without naming it. Choosing "due only" changes R8 and the release question.
- **"Setup refuses."** The draft makes a bad unit a `config` warning, which setup's `readiness` shows as `warn`, while `release` and `publish` refuse. Making setup refuse would block setup over a key it is the place to fix.
- **The drift line.** Every host's `drift` will list `release.unit` once as `new`, as it does for any added key. The intent's "no setup drift" is read as nothing `breaking` or `refresh`. Hiding the `new` line for this key alone would be a special case in `drift()`.
- **Retro is in scope beyond the intent's Affected list (R13).** Without it, a repo with units counts zero releases and never comes due for a retro, and `{name}/v…` tags read wrongly as major releases. Leaving it out would need a follow-up change.
- **Publish's "moved past an unpushed tag" rule for named units** allows `Release …` commits after the tag (R11), so releasing a second unit before publishing the first isn't refused. Keeping today's strict rule would force a publish between two units' releases.
- **The table name `[[release.unit]]`.** It matches `[[shim]]`'s singular form. `[[release.units]]` reads as the Outcome's "list of units". This is a naming call only.
