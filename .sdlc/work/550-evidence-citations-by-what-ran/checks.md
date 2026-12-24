# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The committed records replay

R12: every citation in the repo's history that the judge at the base took, the new one takes, and
none it calls never run was run. It reads history, so only a change to the judge could fail it.

Timeout: 900

```sh
uv run --quiet --script .sdlc/work/550-evidence-citations-by-what-ran/replay.py
```

## The wording rules are gone

R13: the rules that read a citation's wording are out of `evidence.py`, which is at least 200 lines
shorter for it. Only putting them back could fail it.

```sh
f=plugins/factory/scripts/evidence.py
! grep -nE '^(def )?(_home_walk|_home_run|_home_cd|_inside|_scratch|_undoubled|_copied|CITED_COPIED|CWD_RESET)\b' "$f" || exit 1
was=$(git show "$SDLC_BASE:$f" | wc -l)
now=$(wc -l < "$f")
echo "evidence.py: $was lines, now $now"
test "$was" -gt 0 && test $((was - now)) -ge 200
```

## The prompts are shorter

R15: the three prompts that cite evidence lose 600 words between them, and no longer teach how to
word a citation. Only writing the lessons back could fail it.

```sh
cd plugins/factory || exit 1
was=0
now=0
for a in builder resolver reviewer-behaviour; do
  was=$((was + $(git show "$SDLC_BASE:plugins/factory/agents/$a.md" | wc -w)))
  now=$((now + $(wc -w < "agents/$a.md")))
done
echo "the three prompts: $was words, now $now"
test $((was - now)) -ge 600 || exit 1
for f in agents/builder.md agents/resolver.md agents/reviewer-behaviour.md prompts/mend.md; do
  text=$(tr -s '[:space:]' ' ' < "$f")
  for said in substitution Markdown 'response of its own'; do
    case "$text" in *"$said"*) echo "$f says: $said"; exit 1 ;; esac
  done
done
```

## The docs match

R16: the factory README lists none of the removed rules, and `docs/REFERENCE.md` says `copied` is
counted from earlier changes alone. Only an edit undoing either could fail it.

```sh
readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md)
for said in 'cd` home' 'scratch directory' 'copied reply'; do
  case "$readme" in *"$said"*) echo "the README says: $said"; exit 1 ;; esac
done
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`copied`, a reply that repeated the one it replaced, comes only from earlier changes'
```
