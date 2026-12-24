# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The four skills shrank

R20. The skills lost their layout rules in this change; a later change may grow them for its own
reasons, so only this one's diff is held to it.

```sh
for name in idea bug triage retro; do
  now=$(wc -c < "skills/$name/SKILL.md")
  was=$(git show "$SDLC_BASE:skills/$name/SKILL.md" | wc -c)
  test "$was" -gt 0 && test "$now" -lt "$was" || { echo "$name: $was -> $now"; exit 1; }
done
```

## The docs name the interface

R21. Prose that only a rewrite of these pages would lose.

```sh
flat() { tr -s '[:space:]' ' ' < "$1"; }
flat docs/REFERENCE.md | grep -qF 'inbox-commit --from <file>' &&
flat docs/REFERENCE.md | grep -qF 'sdlc.py entries [<id>' &&
flat docs/REFERENCE.md | grep -qF 'retro-commit --from <file>' &&
flat docs/REFERENCE.md | grep -qF '`work.edits`' &&
test "$(grep -c '^Set 2026-10-03-1 Priority: high$' docs/REFERENCE.md)" -eq 1 &&
! flat docs/REFERENCE.md | grep -qF 'inbox-commit <id>' &&
flat AGENTS.md | grep -qF 'one interface, the backend `register_of()` names' &&
grep -qF '| `scripts/register_file.py` |' docs/CONTRIBUTING.md || exit 1
for skill in idea bug triage retro intent; do
  grep -F "/sdlc:$skill<br/>calls:" docs/PROCESS.md | grep -qE 'calls: [^<]* entries,' || exit 1
done
```

## The register module gets the deep review

R22. A line of this repo's own config, which only an edit to it could remove.

```sh
uv run --quiet --script scripts/sdlc.py config | grep -qF '"scripts/register_file.py"'
```

## Close deletes a fixed bug's entry

R23. The old wording said `sdlc.py ship` or `/sdlc:ship` deletes it, in three files.

```sh
for file in docs/REFERENCE.md skills/bug/SKILL.md skills/intent/SKILL.md; do
  text=$(tr -s '[:space:]' ' ' < "$file")
  case "$text" in
    *'ship` deletes'* | *'ship` removes it with the fix'*) echo "$file: old wording"; exit 1 ;;
  esac
  case "$text" in *'`/sdlc:close` deletes'* | *'`/sdlc:close` removes it'*) ;; *) exit 1 ;; esac
done
```
