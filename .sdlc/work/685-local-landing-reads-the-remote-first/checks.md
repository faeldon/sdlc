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

## close-skill-shows-the-pull

R17: close's Step 1 shows `pull`, and its question names the move of the base when it is behind;
prose only a revert of these lines could lose.

```sh
grep -qzE 'When[[:space:]]+the[[:space:]]+JSON[[:space:]]+has[[:space:]]+`pull`,[[:space:]]+show[[:space:]]+what[[:space:]]+the[[:space:]]+landing[[:space:]]+found' skills/close/SKILL.md
grep -qzE 'put[[:space:]]+`bring[[:space:]]+<git.base>[[:space:]]+up[[:space:]]+to[[:space:]]+<remote>.s[[:space:]]+first,[[:space:]]+then`' skills/close/SKILL.md
grep -qzE 'before[[:space:]]+`fast-forward`,[[:space:]]+`<remote>`[[:space:]]+being[[:space:]]+`pull.remote`' skills/close/SKILL.md
```

## release-skill-shows-the-pull

R17: release's Step 1 shows `pull`, and Step 2 asks the pull-and-stop question when it is behind;
prose only a revert of these lines could lose.

```sh
grep -qzE 'When[[:space:]]+the[[:space:]]+JSON[[:space:]]+has[[:space:]]+`pull`,[[:space:]]+show[[:space:]]+what[[:space:]]+the[[:space:]]+release[[:space:]]+found' skills/release/SKILL.md
grep -qzE 'Bring[[:space:]]+<git.base>[[:space:]]+up[[:space:]]+to[[:space:]]+<remote>.s[[:space:]]+and[[:space:]]+stop,[[:space:]]+releasing[[:space:]]+nothing,[[:space:]]+so[[:space:]]+/sdlc:release[[:space:]]+plans[[:space:]]+again[[:space:]]+with[[:space:]]+what[[:space:]]+it[[:space:]]+brings[[:space:]]+in' skills/release/SKILL.md
grep -qzE 'with[[:space:]]+`pull`[[:space:]]+as[[:space:]]+each[[:space:]]+yes[[:space:]]+option' skills/release/SKILL.md
```

## docs-name-the-landing-pull

R18: REFERENCE.md says close and release pull after their yes, when they refuse, that a release
which pulled stops, and that `--check` reads by `ls-remote` alone; AGENTS.md names the new callers
and the pull before close's merge. Prose only a revert could lose.

```sh
grep -qzE 'A[[:space:]]+local[[:space:]]+landing[[:space:]]+reads[[:space:]]+the[[:space:]]+remote[[:space:]]+first[[:space:]]+too' docs/REFERENCE.md
grep -qzE 'make[[:space:]]+the[[:space:]]+same[[:space:]]+pull,[[:space:]]+after[[:space:]]+their[[:space:]]+yes' docs/REFERENCE.md
grep -qzE '`ahead`,[[:space:]]+`behind`[[:space:]]+under[[:space:]]+`--check`[[:space:]]+alone,[[:space:]]+`pulled`[[:space:]]+in[[:space:]]+the[[:space:]]+run[[:space:]]+alone' docs/REFERENCE.md
grep -qzE 'a[[:space:]]+base[[:space:]]+diverged[[:space:]]+from[[:space:]]+the[[:space:]]+remote.s,[[:space:]]+one[[:space:]]+the[[:space:]]+pull[[:space:]]+left[[:space:]]+behind' docs/REFERENCE.md
grep -qzE 'a[[:space:]]+remote[[:space:]]+it[[:space:]]+can.t[[:space:]]+read[[:space:]]+while[[:space:]]+`git.push`[[:space:]]+names[[:space:]]+that[[:space:]]+landing' docs/REFERENCE.md
grep -qzE 'A[[:space:]]+release[[:space:]]+that[[:space:]]+pulled[[:space:]]+stops[[:space:]]+there,[[:space:]]+releasing[[:space:]]+nothing' docs/REFERENCE.md
grep -qzE 'read[[:space:]]+the[[:space:]]+remote[[:space:]]+by[[:space:]]+`ls-remote`[[:space:]]+alone' docs/REFERENCE.md
grep -qzE 'which[[:space:]]+close[[:space:]]+and[[:space:]]+release[[:space:]]+also[[:space:]]+make[[:space:]]+after[[:space:]]+their[[:space:]]+yes,[[:space:]]+inside[[:space:]]+its[[:space:]]+approval[[:space:]]+rather[[:space:]]+than[[:space:]]+as[[:space:]]+exceptions' AGENTS.md
grep -qzE 'Its[[:space:]]+merge[[:space:]]+is[[:space:]]+preceded[[:space:]]+by[[:space:]]+the[[:space:]]+pull' AGENTS.md
```
