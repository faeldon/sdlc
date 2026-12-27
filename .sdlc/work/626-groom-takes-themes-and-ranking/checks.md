# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The groom proposes themes

R5 and R7 are prose the model follows: the groom's side file proposes a theme for each `themeless`
id in its table's theme column, and Step 5 writes `Set` lines for themes and given priorities.
Only a revert of that prose could fail it.

```sh
grep -q '`themeless`' skills/idea/groom.md &&
tr -s '[:space:]' ' ' < skills/idea/groom.md | grep -qF 'id kind action theme why' &&
tr -s '[:space:]' ' ' < skills/idea/groom.md | grep -qF '**A theme for each `themeless` id** not retired, moved or not' &&
tr -s '[:space:]' ' ' < skills/idea/SKILL.md | grep -qE '\*\*`--groom`:\*\* .{0,200}`Set <id> Theme: <theme>`.{0,120}`Set <id> Priority: <word>`'
```

## The groom never proposes a priority

R6 is the rule that the model leaves the priority cell empty, which no script can tell apart from
a person's word; only a revert of the side file's sentence could fail it.

```sh
grep -q '`unranked`' skills/idea/groom.md &&
tr -s '[:space:]' ' ' < skills/idea/groom.md | grep -qF 'id title milestone cost value age priority' &&
tr -s '[:space:]' ' ' < skills/idea/groom.md | grep -qF 'The groom never proposes a priority: the cell stays empty.' &&
tr -s '[:space:]' ' ' < skills/idea/groom.md | grep -qF 'a `Priority:` line is written only where the person gave it'
```

## The themes pass is gone

R9 and R10 remove an argument, a nudge and its constant; only putting them back could fail it.

```sh
! grep -rn -e '--themes' skills/idea skills/status skills/bug &&
! cat docs/REFERENCE.md README.md scripts/sdlc.py | tr -s '[:space:]' ' ' | grep -qF 'idea --themes' &&
! grep -n 'THEMELESS' scripts/sdlc.py &&
tr -s '[:space:]' ' ' < skills/idea/SKILL.md | grep -qF 'any other starting with `--` is refused, naming `--retire` and `--groom`'
```

## The docs name the groom for themes

R11: each doc that named the themes pass names the groom's theme part instead; only a revert of
that prose could fail it.

```sh
for f in docs/REFERENCE.md skills/status/SKILL.md skills/bug/SKILL.md README.md docs/PROCESS.md; do
  tr -s '[:space:]' ' ' < "$f" | grep -qF 'a theme for every idea and bug with none' || { echo "$f"; exit 1; }
done &&
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'for the person to rank at `edit a row`; it never ranks one itself' &&
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'any line of a bug but its `Theme:` and `Priority:`'
```
