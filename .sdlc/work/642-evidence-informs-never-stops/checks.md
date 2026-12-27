# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## No prompt asks for a citation

R10: only putting the citation rules back in a prompt could fail it.

```sh
F=plugins/factory
for f in $F/agents/builder.md $F/agents/resolver.md $F/prompts/patch.md $F/prompts/resolve.md $F/prompts/train-resolve.md $F/prompts/mend.md; do
  t=$(tr -s '[:space:]' ' ' < "$f")
  for rule in '$ <command>' 'cited negated' 'cite a green run' 'run that command again unpiped' 'Run each command named again' 'cite the search'; do
    case "$t" in *"$rule"*) echo "$f still says: $rule"; exit 1;; esac
  done
done
for f in $F/agents/builder.md $F/agents/resolver.md; do
  tr -s '[:space:]' ' ' < "$f" | grep -qF 'End it with `## Evidence`:** what you ran and what it showed, in prose' || { echo "$f"; exit 1; }
done
tr -s '[:space:]' ' ' < $F/prompts/mend.md | grep -qF 'Run what your report rests on, then reply again, the whole reply, ending with ## Evidence saying what you ran and what it showed.' || exit 1
tr -s '[:space:]' ' ' < $F/skills/build/SKILL.md | grep -qF 'a report whose session ran nothing or whose evidence record is missing' || exit 1
! tr -s '[:space:]' ' ' < $F/skills/build/SKILL.md | grep -qF 'a cited command'
```

## The reviewers and the approver read the record

R11: only removing the pointer from one of the three prompts could fail it.

```sh
for f in reviewer-code reviewer-test approver; do
  t=$(tr -s '[:space:]' ' ' < "plugins/factory/agents/$f.md")
  for want in 'build/<kind>-<n>.evidence.md' 'a claim in the report the record contradicts is a finding weighed like any other' 'named with the record' 'never a refusal of how the report is worded'; do
    case "$t" in *"$want"*) ;; *) echo "$f lacks: $want"; exit 1;; esac
  done
done
```

## The citation judge is gone

R12: only defining one of the judge's names again, or regrowing `evidence.py`, could fail it.

```sh
! git grep -n -E '^(def (cited_commands|citations_digest|never_ran_findings|_never_ran_shape|_expected_run|_found|_wrong|_inside_run|_unread_run|replaced_digest|never_ran_line)\(|(CITED_[A-Z_]+|SHAPE_[A-Z_]+|READ_NOT_RUN|EVIDENCE_NO_SECTION|EVIDENCE_CITES_NOTHING)[ :])' -- plugins/factory/scripts || exit 1
! git grep -n -E '^(def (cited_commands|citations_digest|never_ran_findings|_never_ran_shape|replaced_digest|never_ran_line)\(|(CITED_NEVER_RAN|CITED_RED_RUN|CITED_PART_RUN|CITED_NO_EXIT|CITED_REFUSED|CITED_HOOK_REFUSED|READ_NOT_RUN|EVIDENCE_NO_SECTION|EVIDENCE_CITES_NOTHING)[ :])' -- scripts || exit 1
! grep -n -E 'evidence\.(CITED_|READ_NOT_RUN|EVIDENCE_NO_SECTION|EVIDENCE_CITES_NOTHING)' plugins/factory/scripts/factory.py || exit 1
test "$(wc -l < plugins/factory/scripts/evidence.py)" -le 1200
```

## The docs drop the citation judge

R13: only rewording the docs back to the judge could fail it.

```sh
readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md)
case "$readme" in *'**Shown, not said.** Working, high-quality code matters more than a step that adds nothing to it: proof of a claim is welcome, and never required'*) ;; *) echo "README principle"; exit 1;; esac
for stale in 'cited as `$ <command>`' "a reply's citations" 'A citation of the command as it ran still matches' 'A citation the check refuses is a stop' 'a reply whose evidence fails'; do
  case "$readme" in *"$stale"*) echo "README still says: $stale"; exit 1;; esac
done
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`record_findings`, beside them' || exit 1
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'come only from changes built before 642' || exit 1
tr -s '[:space:]' ' ' < docs/RETRO-SCORECARD.md | grep -qF 'autonomy.record_findings' || exit 1
! tr -s '[:space:]' ' ' < docs/FEATURES.md | grep -qF 'for the evidence check' || exit 1
! tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF "evidence check's citations" || exit 1
! tr -s '[:space:]' ' ' < plugins/factory/scripts/evidence.py | grep -qF 'cites commands in its' || exit 1
tr -s '[:space:]' ' ' < plugins/factory/scripts/evidence.py | grep -qF 'The record is written for the reviewers and the person' || exit 1
grep -qF 'for the reviewers and the person ' plugins/factory/scripts/evidence.py
```
