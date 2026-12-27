# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## Setup asks the landing question

R8: `drafts.md` Step 2 runs `pr-check --setup`, asks the question with its `(local / pr)` answers
on GitHub alone, shows the facts with `unknown` for an unread one, and proposes `recommend` or
nothing. Only a revert of that paragraph could fail it.

```sh
f=skills/setup/drafts.md
t=$(tr -s '[:space:]' ' ' < "$f")
grep -qF 'scripts/sdlc.py pr-check --setup' "$f" &&
printf '%s' "$t" | grep -qF 'Should changes land through pull requests on GitHub, opened and merged there, rather than here? (local / pr)' &&
printf '%s' "$t" | grep -qF 'on a first setup where the person picked GitHub, or whenever `readiness`'"'"'s `land` item says `not chosen`; never on a repo tracked locally' &&
printf '%s' "$t" | grep -qF 'a null one as `unknown (<its why>)`' &&
printf '%s' "$t" | grep -qF '`requires pull requests: yes / no`' &&
printf '%s' "$t" | grep -qF '`owned by an organisation: yes / no`' &&
printf '%s' "$t" | grep -qF 'people with commits on <base> in the last <days> days' &&
printf '%s' "$t" | grep -qF 'Propose `recommend`, with `recommend_why`; when it is null, propose no answer'
```

## A refused pr writes nothing

R9: a `pr` that `pr-check --setup` refuses is said before Step 4, with each `unmet` line's `do`,
drafts no `land` line, and on an update with a file register names `/sdlc:setup register`, then
`/sdlc:setup`. Only a revert of those sentences could fail it.

```sh
t=$(tr -s '[:space:]' ' ' < skills/setup/drafts.md)
printf '%s' "$t" | grep -qF 'When the answer is `pr` and `pr-check` exited 1, say each `unmet` prerequisite with its `do` now, before Step 4, and draft no `land` line for it' &&
printf '%s' "$t" | grep -qF 'the item stays `not chosen`, and a later setup asks again' &&
printf '%s' "$t" | grep -qF 'the way on it names is `/sdlc:setup register`, then `/sdlc:setup`'
```

## Either answer is written

R10: Step 3's config bullet writes `[git] land` for either answer, with a comment, and on a first
setup's `pr` with no register file also `[register] backend = "issues"`. Only a revert could fail
it.

```sh
t=$(tr -s '[:space:]' ' ' < skills/setup/drafts.md)
printf '%s' "$t" | grep -qF 'Include `[git] land` whenever Step 2 asked it and `pr-check` didn'"'"'t refuse the answer: `"local"` or `"pr"`, with a comment saying it was asked at setup, so it is asked once' &&
printf '%s' "$t" | grep -qF 'With `"pr"` on a first setup whose `assumed` names `register.backend`, also `[register] backend = "issues"`'
```

## No bare pr-check offer

R11: `SKILL.md` names `pr-check` only in its one `allowed-tools` rule, Step 0's complete path and
Step 6 offer none, and Step 6 reports the landing answer beside attribution's. Only a revert could
fail it.

```sh
f=skills/setup/SKILL.md
test "$(grep -c 'pr-check' "$f")" = 1 &&
grep -qF "scripts/sdlc.py pr-check --setup *)'" "$f" &&
tr -s '[:space:]' ' ' < "$f" | grep -qF 'Then the attribution and landing answers, when Step 2 asked them, and what each wrote' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF "Nothing below applies but Step 6's refresh commit, for \`uncommitted\`"
```

## The docs name the landing question

R12: REFERENCE.md's *To switch* and *After an update*, CONTRIBUTING.md's tracker methods,
README.md's setup paragraph and AGENTS.md's *Setup* line each say what setup now does. Only a
revert could fail it.

```sh
ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md)
printf '%s' "$ref" | grep -qF "**To switch,** answer \`pr\` to \`/sdlc:setup\`'s landing question" &&
printf '%s' "$ref" | grep -qF 'the register moves first: `/sdlc:setup register`, then `/sdlc:setup` asks again' &&
printf '%s' "$ref" | grep -qF 'it also asks the landing question once, whether changes land through pull requests' &&
tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF '`land_facts(base, since, timeout)`: the evidence setup'"'"'s landing question shows' &&
tr -s '[:space:]' ' ' < README.md | grep -qF 'Tracked on GitHub, it also asks whether changes land through pull requests' &&
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'share one rule, `drift_pending()` or `land_unchosen()`'
```
