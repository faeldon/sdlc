# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
> limit and leaves the working tree as it found it, so any command failing outside an `if` or
> `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The docs name the keyed lists, the Tests section and kept reports

R13: prose in the reference and the retro skill, which only an edit back could take out.

```sh
grep -qzE 'ranked[[:space:]]+apart[[:space:]]+per[[:space:]]+kind' docs/REFERENCE.md
grep -qzE '`co_change`[[:space:]]+under[[:space:]]+the[[:space:]]+kind' docs/REFERENCE.md
grep -qF '`mixed`' docs/REFERENCE.md
grep -qzE 'and[[:space:]]+`files`:[[:space:]]+the[[:space:]]+ten[[:space:]]+files' docs/REFERENCE.md
grep -qF 'sdlc-retro-tests.json' docs/REFERENCE.md
grep -qzE 'Test[[:space:]]+figure[[:space:]]+\|[[:space:]]+Value[[:space:]]+\|[[:space:]]+Last[[:space:]]+retrospective[[:space:]]+\|[[:space:]]+Change' docs/REFERENCE.md
grep -qzE '`\{\{experience\}\}`[[:space:]]+and[[:space:]]+`\{\{tests\}\}`[[:space:]]+are[[:space:]]+optional' docs/REFERENCE.md
grep -qzE 'prints[[:space:]]+a[[:space:]]+kept[[:space:]]+report' docs/REFERENCE.md
grep -qzE 'exit[[:space:]]+non-zero[[:space:]]+when[[:space:]]+the[[:space:]]+report[[:space:]]+is[[:space:]]+missing[[:space:]]+or[[:space:]]+stale' docs/REFERENCE.md
grep -qzE 'same[[:space:]]+kind[[:space:]]+of[[:space:]]+run' docs/REFERENCE.md
grep -qzE 'ranked[[:space:]]+apart[[:space:]]+under[[:space:]]+`code`' skills/retro/SKILL.md
grep -qzE 'under[[:space:]]+the[[:space:]]+kind[[:space:]]+both[[:space:]]+files[[:space:]]+share[[:space:]]+or[[:space:]]+`mixed`' skills/retro/SKILL.md
grep -qzE '`files`,[[:space:]]+the[[:space:]]+ten[[:space:]]+files[[:space:]]+by[[:space:]]+seconds' skills/retro/SKILL.md
grep -qF '`hotspots.code`' skills/retro/SKILL.md
```

## No gate loads the tally

R18: no gate file names the plugin or its switch; only an edit adding one could fail it.

```sh
test -f check.sh
test -f tests/remote_gate.py
test -f tests/conftest.py
test -d .github/workflows
grep -rlE 'suite_tally|SUITE_TALLY_DIR' check.sh tests/remote_gate.py tests/conftest.py .github/workflows | grep -c . | grep -qx 0
```

## This repo's retro reads the kept record

R22: this repo's own config, which only an edit back could change.

```sh
grep -qF 'test_times = ["uv run --quiet --script .sdlc/suite-cost.py times"]' .sdlc/config.toml
grep -A3 '^indicators = \[' .sdlc/config.toml | tail -1 | grep -qF '"uv run --quiet --script .sdlc/suite-cost.py processes",'
grep -qzE 'within[[:space:]]+two[[:space:]]+days[[:space:]]+of[[:space:]]+a[[:space:]]+retrospective' .sdlc/config.toml
```

## Contributing names the suite record

R23: prose beside the impact map's rebuild under *The gate*, which only an edit back could take out.
The first grep keeps it there: from the map's build command to the record's, no `#`, so no
heading, comes between.

```sh
grep -qzE 'tests/impact_map\.py[[:space:]]+build`([^#]|[[:space:]])*uv[[:space:]]+run[[:space:]]+--group[[:space:]]+dev[[:space:]]+python[[:space:]]+tests/suite_tally\.py[[:space:]]+build' docs/CONTRIBUTING.md
grep -qzE 'outside[[:space:]]+any[[:space:]]+gate' docs/CONTRIBUTING.md
grep -qzE "test's[[:space:]]+own[[:space:]]+process[[:space:]]+starts" docs/CONTRIBUTING.md
grep -qzE 'within[[:space:]]+two[[:space:]]+days[[:space:]]+before[[:space:]]+a[[:space:]]+retrospective' docs/CONTRIBUTING.md
```
