# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## grill.md is read only once the grilling is taken

R1: the pointer and its condition are prose in Step 1, which only a revert of that sentence
removes.

```sh
s=$(sed -n '/^## Step 1/,/^## Step 2/p' skills/idea/SKILL.md | tr -s '[:space:]' ' ')
for w in 'Only after a yes, read `grill.md`' '(`${CLAUDE_PLUGIN_ROOT}/skills/idea/grill.md`)'; do
  case "$s" in *"$w"*) ;; *) echo "Step 1 lacks: $w"; exit 1 ;; esac
done
```

## The grilling is offered on named signs and never forced

R2: the two conditions, the three signs, the literal offer and where it is never made are prose
in Step 1.

```sh
s=$(sed -n '/^## Step 1/,/^## Step 2/p' skills/idea/SKILL.md | tr -s '[:space:]' ' ')
for w in 'nothing earlier in this session discussed the idea' \
  'no outcome a person could check' 'several things that could each be built alone' \
  'a decision the entry would leave open, which whoever builds it would have to guess' \
  'Offer it once, in plain text' '`Grill it before filing? (yes / file it as told)`' \
  'Any other answer goes on to Step 3 exactly as it would have' \
  'Never offer it for an edit, a retirement, `--retire`, `--themes`, an idea already discussed, or one that turns out to be a bug'; do
  case "$s" in *"$w"*) ;; *) echo "Step 1 lacks: $w"; exit 1 ;; esac
done
```

## A round settles what it can, with a recommendation each

R3: the rounds' shape and their stop rules are prose in `grill.md`.

```sh
s=$(tr -s '[:space:]' ' ' < skills/idea/grill.md)
for w in 'one message of plain text, never a dialog' \
  'numbers the decisions that depend on no decision still open, and only those' \
  'each with a recommended answer and one line on why' \
  '**A bare `yes`** takes every recommendation in the round' \
  '**A number with an answer** changes that one decision' \
  '**Nothing is open:**' '**The person says to file now:**' \
  '**After the third round,** with decisions still open: offer to file what is settled'; do
  case "$s" in *"$w"*) ;; *) echo "grill.md lacks: $w"; exit 1 ;; esac
done
```

## Facts are looked up by Explore, never asked

R4: the lookups are prose in `grill.md`.

```sh
s=$(tr -s '[:space:]' ' ' < skills/idea/grill.md)
for w in 'is a fact, not a decision: never put it to the person' \
  'with an agent of its own, all of them in one message' \
  '`subagent_type: "Explore"` and never another type' \
  'citing the path it was read from' \
  'leaves a decision instead: put it in that round, saying it couldn'"'"'t be looked up'; do
  case "$s" in *"$w"*) ;; *) echo "grill.md lacks: $w"; exit 1 ;; esac
done
```

## A grilling's notes keep whose word each line is

R7: the notes row and its headings are prose in Step 3.

```sh
s=$(sed -n '/^## Step 3/,/^## Step 4/p' skills/idea/SKILL.md | tr -s '[:space:]' ' ')
for w in '| A grilling |' 'each decision the person settled, as theirs, a bare yes to a recommendation included' \
  'each fact an Explore agent found, as looked up, with its path' \
  'its recommendation written as a recommendation, never as the person'"'"'s' \
  'A grilling'"'"'s notes go under the discussion'"'"'s line' \
  '## Decided by the person' '## Looked up' '## Still open' 'Recommended, not decided:'; do
  case "$s" in *"$w"*) ;; *) echo "Step 3 lacks: $w"; exit 1 ;; esac
done
```

## A split is recommended with why, its After lines only where one waits

R8: when a split is drafted, and how its `After:` lines are written, is prose in Step 3.

```sh
s=$(sed -n '/^## Step 3/,/^## Step 4/p' skills/idea/SKILL.md | tr -s '[:space:]' ' ')
for w in 'After a grilling or a discussion, never for an idea filed as told' \
  'each of which could be built and landed on its own' 'Say why in one line before the drafts' \
  'its own notes, which stand alone' \
  'names a sibling'"'"'s id only where that seed has to wait for it' \
  'or have it filed as one'; do
  case "$s" in *"$w"*) ;; *) echo "Step 3 lacks: $w"; exit 1 ;; esac
done
```

## The description says what the skill now does

R12: the frontmatter's description names the offer and the filing of several.

```sh
d=$(sed -n 's/^description: //p' skills/idea/SKILL.md)
for w in 'offers to grill an unclear one nobody discussed' 'facts looked up by Explore agents' \
  'or several entries when the idea is better split' '("File <id>, <id>" for several)' \
  'Not for something already broken'; do
  case "$d" in *"$w"*) ;; *) echo "description lacks: $w"; exit 1 ;; esac
done
```

## The maps and the reference say what idea now does

R13: four docs restate the skill, each a line only a revert takes back.

```sh
grep '^- \*\*`/sdlc:idea`\*\*' docs/FEATURES.md | grep -F 'offered a grilling' | grep -qF '`File <id>, <id>` commit' &&
grep -F 'idea["/sdlc:idea<br/>' docs/PROCESS.md | grep -qF 'Explore agents look facts up' &&
grep '^| `/sdlc:idea` |' README.md | grep -qF 'offered a grilling' &&
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'each fact an Explore agent found is marked as looked up, with its path, and each decision still open is marked open'
```

## The grilling's method is credited, its text the plugin's

R14: `NOTICE` credits the method with no text used, and `grill.md` names no outside source.

```sh
tr -s '[:space:]' ' ' < NOTICE | grep -qF 'skills/idea/grill.md is written for this plugin. Its method' &&
tr -s '[:space:]' ' ' < NOTICE | grep -qF "is the idea behind Matt Pocock's grilling skill. No text of that skill is used." &&
! grep -qi 'pocock' skills/idea/grill.md
```
