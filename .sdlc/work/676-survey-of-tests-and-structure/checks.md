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

## survey-skill-says-its-rules

R13: the skill's rules are prose a model follows, so only an edit that drops one could fail this;
each grep pins one rule's words in `skills/survey/SKILL.md`.

```sh
grep -qzE 'subagent_type:[[:space:]]+"Explore"' skills/survey/SKILL.md
grep -qzE 'Spawn[[:space:]]+the[[:space:]]+readers[[:space:]]+in[[:space:]]+one[[:space:]]+message' skills/survey/SKILL.md
grep -qzE 'spawn[[:space:]]+the[[:space:]]+checkers[[:space:]]+in[[:space:]]+one[[:space:]]+message,[[:space:]]+each[[:space:]]+an[[:space:]]+Explore' skills/survey/SKILL.md
grep -qzE 'holds[[:space:]]+only[[:space:]]+its[[:space:]]+rows[[:space:]]+from[[:space:]]+the[[:space:]]+reading[[:space:]]+list' skills/survey/SKILL.md
grep -qzE 'never[[:space:]]+a[[:space:]]+host[[:space:]]+command.s[[:space:]]+output[[:space:]]+or[[:space:]]+`retro.evidence`' skills/survey/SKILL.md
grep -qzE 'run[[:space:]]+no[[:space:]]+command[[:space:]]+and[[:space:]]+write[[:space:]]+nothing' skills/survey/SKILL.md
grep -qzE 'tries[[:space:]]+to[[:space:]]+refute[[:space:]]+each[[:space:]]+finding' skills/survey/SKILL.md
grep -qzE '`holds`,[[:space:]]+`in[[:space:]]+part`[[:space:]]+or[[:space:]]+`does[[:space:]]+not[[:space:]]+hold`,[[:space:]]+with[[:space:]]+a[[:space:]]+corrected[[:space:]]+figure' skills/survey/SKILL.md
grep -qzE 'what[[:space:]]+the[[:space:]]+fix[[:space:]]+would[[:space:]]+break[[:space:]]+and[[:space:]]+what[[:space:]]+still[[:space:]]+covers[[:space:]]+the[[:space:]]+behaviour' skills/survey/SKILL.md
grep -qzE 'the[[:space:]]+corrected[[:space:]]+figure,[[:space:]]+never[[:space:]]+the[[:space:]]+reader.s' skills/survey/SKILL.md
grep -qzE '`##[[:space:]]+Tests`[[:space:]]+and[[:space:]]+`##[[:space:]]+Code`' skills/survey/SKILL.md
grep -qzE 'With[[:space:]]+`cost.code`[[:space:]]+unmeasured,[[:space:]]+the[[:space:]]+report[[:space:]]+proposes[[:space:]]+no[[:space:]]+structure[[:space:]]+seed' skills/survey/SKILL.md
grep -qzE 'sdlc:idea[[:space:]]+<theme>:[[:space:]]+<what[[:space:]]+to[[:space:]]+do>[[:space:]]+\(findings[[:space:]]+in[[:space:]]+<report[[:space:]]+path>\)' skills/survey/SKILL.md
grep -qzE 'one[[:space:]]+line[[:space:]]+per[[:space:]]+theme' skills/survey/SKILL.md
grep -qzE 'A[[:space:]]+code[[:space:]]+theme[[:space:]]+is[[:space:]]+printed[[:space:]]+before[[:space:]]+any[[:space:]]+test[[:space:]]+theme[[:space:]]+whose[[:space:]]+cost[[:space:]]+it[[:space:]]+causes' skills/survey/SKILL.md
grep -qzE 'it[[:space:]]+files[[:space:]]+nothing' skills/survey/SKILL.md
```

## pruning-pass-retired

R17: the docs' words and the README's row are text a revert alone would bring back or take out.

```sh
grep -rlzE 'pruning[[:space:]]+pass' skills docs scripts AGENTS.md README.md .sdlc/config.toml | wc -l | grep -qx ' *0'
grep -qzE '\|[[:space:]]+`/sdlc:survey`[[:space:]]+\|' README.md
grep -qzE '`review-pr`,[[:space:]]+`survey`,[[:space:]]+and[[:space:]]+the[[:space:]]+factory' AGENTS.md
```
