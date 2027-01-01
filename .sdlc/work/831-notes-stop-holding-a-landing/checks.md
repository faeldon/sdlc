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

## The approver's prompt defines the unchecked note once

R1: the prompt gives the `- UNCHECKED:` line's form exactly once, says to use it when unsure, and
that it is never a reason to escalate; only an edit to the prompt's prose could undo that.

```sh
grep -qzE 'UNCHECKED:[[:space:]]+<what[[:space:]]+no[[:space:]]+reviewer[[:space:]]+checked>[[:space:]]+—[[:space:]]+<why[[:space:]]+it[[:space:]]+is[[:space:]]+worth[[:space:]]+seeing>' plugins/factory/agents/approver.md
grep -czE 'UNCHECKED:[[:space:]]+<what[[:space:]]+no[[:space:]]+reviewer[[:space:]]+checked>[[:space:]]+—[[:space:]]+<why[[:space:]]+it[[:space:]]+is[[:space:]]+worth[[:space:]]+seeing>(.|[[:space:]])*UNCHECKED:[[:space:]]+<what[[:space:]]+no[[:space:]]+reviewer[[:space:]]+checked>[[:space:]]+—[[:space:]]+<why[[:space:]]+it[[:space:]]+is[[:space:]]+worth[[:space:]]+seeing>' plugins/factory/agents/approver.md | grep -qx 0
grep -qzE 'When[[:space:]]+unsure[[:space:]]+which[[:space:]]+kind[[:space:]]+a[[:space:]]+note[[:space:]]+is,[[:space:]]+use[[:space:]]+`-[[:space:]]+UNCHECKED:`' plugins/factory/agents/approver.md
grep -qzE 'never[[:space:]]+a[[:space:]]+reason[[:space:]]+to[[:space:]]+escalate,[[:space:]]+never[[:space:]]+an[[:space:]]+`-[[:space:]]+ESCALATED:`[[:space:]]+line,[[:space:]]+never[[:space:]]+a[[:space:]]+look' plugins/factory/agents/approver.md
grep -qzE 'as[[:space:]]+a[[:space:]]+`-[[:space:]]+SHOWN:`[[:space:]]+line,[[:space:]]+or[[:space:]]+`-[[:space:]]+UNCHECKED:`[[:space:]]+\(below\)' plugins/factory/agents/approver.md
```

## The land skill reports the notes of a landing nobody saw

R9: Step 4 lists the loop's `notes` under each change, and the rule for which note asks is said
once, in Step 0; only an edit to the skill's prose could undo either.

```sh
grep -qzE 'List[[:space:]]+each[[:space:]]+item[[:space:]]+of[[:space:]]+the[[:space:]]+loop.s[[:space:]]+`notes`,[[:space:]]+a[[:space:]]+change[[:space:]]+no[[:space:]]+person.s[[:space:]]+yes[[:space:]]+covered' plugins/factory/skills/land/SKILL.md
grep -qzE 'notes[[:space:]]+on[[:space:]]+what[[:space:]]+went[[:space:]]+unchecked' plugins/factory/skills/land/SKILL.md
grep -czE 'notes[[:space:]]+on[[:space:]]+what[[:space:]]+went[[:space:]]+unchecked(.|[[:space:]])*notes[[:space:]]+on[[:space:]]+what[[:space:]]+went[[:space:]]+unchecked' plugins/factory/skills/land/SKILL.md | grep -qx 0
```

## No doc says a plain note makes the landing ask

R12: no doc, prompt or docstring still names the old heading or the old signal's words, and the
README and REFERENCE name the unchecked note and the new heading; only a revert could bring the
old words back.

```sh
grep -rlzE --include='*.py' --include='*.md' --include='*.toml' -e 'Shown[[:space:]]+at[[:space:]]+landing' -e 'notes[[:space:]]+to[[:space:]]+see[[:space:]]+at[[:space:]]+landing' plugins docs scripts | grep -c . | grep -qx 0
grep -qzE -- '-[[:space:]]+UNCHECKED:' plugins/factory/README.md
grep -qzE -- '-[[:space:]]+UNCHECKED:' docs/REFERENCE.md
grep -qzE "Approver's[[:space:]]+notes:" plugins/factory/README.md
grep -qzE "Approver's[[:space:]]+notes:" docs/REFERENCE.md
```
