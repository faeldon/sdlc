# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## Filing drafts the notes

R15: both filing skills hold the three rows and both source lines, which only taking the text out
would change.

```sh
set -e
for f in skills/idea/SKILL.md skills/bug/SKILL.md; do
  t=$(tr -s '[:space:]' ' ' < "$f")
  for s in 'whether there is more than the entry says' '| A discussion |' 'is obvious | None |' \
    'not trivial | Your own reading' '> From a discussion with the person on' \
    "> The supervisor's reading, not discussed; shown in the filing question on" \
    'each get notes that stand alone'; do
    printf '%s' "$t" | grep -qF -- "$s" || { echo "$f lacks: $s"; exit 1; }
  done
done
```

## The question names the notes

R16: both skills show the notes whole and never a credential in them, and their question, with
notes, says they are kept and where, while the one without stays as it was. The preview has its
test; this wording only an edit changes.

```sh
set -e
for f in skills/idea/SKILL.md:idea skills/bug/SKILL.md:bug; do
  kind=${f##*:}; f=${f%:*}
  t=$(tr -s '[:space:]' ' ' < "$f")
  for s in 'Show them whole, beside the entry' 'never a password, token or key' \
    "\`Append this $kind to .sdlc/work/inbox.md as <id> and commit it as \"File <id>\"? (yes / edit it / no)\`" \
    'With design notes, ask instead:' \
    'keep its notes, uncommitted, in .sdlc/reports/notes/<id>.md? (yes / edit it / no)'; do
    printf '%s' "$t" | grep -qF -- "$s" || { echo "$f lacks: $s"; exit 1; }
  done
done
tr -s '[:space:]' ' ' < skills/bug/SKILL.md | grep -qF 'keep the notes of <ids with notes>, uncommitted, in .sdlc/reports/notes/<id>.md? (yes / edit them / no)'
```

## Notes follow the commit

R17: both skills run `inbox-commit` with `--notes`, then write at the path it reported, none where
it is null, and say a retirement takes the notes with it. It is an order of prose steps, which only
an edit to them changes.

```sh
set -e
for f in skills/idea/SKILL.md skills/bug/SKILL.md; do
  t=$(tr -s '[:space:]' ' ' < "$f")
  printf '%s' "$t" | grep -q 'inbox-commit <id> --reason <id>=<reason> --notes <id>.*Then the notes, once it is committed.*A null `path`.*write none' || { echo "$f: order"; exit 1; }
  printf '%s' "$t" | grep -qF 'until the human says yes,** the notes included' || { echo "$f: the yes"; exit 1; }
  printf '%s' "$t" | grep -q '[Ff]or a retirement.*its design notes, if it has any, are removed with it' || { echo "$f: retirement"; exit 1; }
done
```

## A short entry

R18: both skills ask for a short entry and send the reasoning to the notes, a wording only an edit
to it changes.

```sh
set -e
for f in skills/idea/SKILL.md skills/bug/SKILL.md; do
  t=$(tr -s '[:space:]' ' ' < "$f")
  printf '%s' "$t" | grep -q 'Keep it short: a title, two to four lines of what and why.*key lines.*The reasoning goes in the design notes' || { echo "$f"; exit 1; }
done
tr -s '[:space:]' ' ' < skills/bug/SKILL.md | grep -qF 'what and why, how to see it, and its key lines'
```

## Who files notes

R19: no skill but the two that file passes `--notes`, and bug's says which of its bugs get none.
Only adding the option to another skill, or taking bug's words out, would fail it.

```sh
set -e
found=$(grep -rlE 'inbox-commit.*--notes' skills plugins/factory/skills | sort | tr '\n' ' ')
test "$found" = 'skills/bug/SKILL.md skills/idea/SKILL.md ' || { echo "passed by: $found"; exit 1; }
t=$(tr -s '[:space:]' ' ' < skills/bug/SKILL.md)
printf '%s' "$t" | grep -qF 'A bug from a review report gets them only when the person discussed it'
printf '%s' "$t" | grep -qF 'a bug in the plugin, met in a host, never'
```

## Intent takes the notes

R20: intent reads the notes before it drafts, names them, and runs `take-notes` after writing the
intent and before `sync`, a batch once a change. The order is prose, which only an edit changes.

```sh
set -e
t=$(tr -s '[:space:]' ' ' < skills/intent/SKILL.md)
printf '%s' "$t" | grep -q "Its design notes, before you draft anything.*a batch's groups included.*## Step 1.*design notes: <id>, <id>.*## Step 5.*replace the template body.*sdlc.py take-notes <NNN>.*sdlc.py sync <NNN>"
b=$(tr -s '[:space:]' ' ' < skills/intent/batch.md)
printf '%s' "$b" | grep -q 'Read the notes of every id in every group.*Write its intent.*`take-notes`.*`sync` it'
```

## Spec reads the notes

R21: the spec skill reads the change's notes after the intent, and takes a supervisor's reading as
a proposal. Only taking the paragraph out would fail it.

```sh
set -e
t=$(tr -s '[:space:]' ' ' < skills/spec/SKILL.md)
printf '%s' "$t" | grep -q "intent.md\` in full.*\`.sdlc/reports/notes.md\` in the same checkout, when it exists.*A supervisor's reading is a proposal, not the person's decision.*## Step 1"
```

## Build and drop say so

R22: the seed path starts from the notes `seed` wrote, a change's build adds after the notes
`take-notes` moved rather than over them, and drop shows the seeds they go back to, its preview
included. Only an edit to that prose would fail it.

```sh
set -e
s=$(tr -s '[:space:]' ' ' < plugins/factory/skills/build/seed.md)
printf '%s' "$s" | grep -q 'Start from the `notes.md` that `seed` wrote.*discussed with the person since'
b=$(tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md)
printf '%s' "$b" | grep -qF 'add what was discussed since after them, never in their place'
d=$(tr -s '[:space:]' ' ' < skills/drop/SKILL.md)
printf '%s' "$d" | grep -q '## Step 2.*the seeds its design notes go back to.*## Step 3.*Design notes go back to: <ids>` as the `preview`'
```

## Docs

R23: each doc names what this change added, and none says the notes begin at build. Only a revert
of the text would fail it.

```sh
set -e
r=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md)
for s in '.sdlc/reports/notes/<id>.md' '`work.notes`' 'inbox-commit --notes <id>' 'sdlc.py take-notes <NNN>'; do
  printf '%s' "$r" | grep -qF -- "$s" || { echo "REFERENCE.md lacks: $s"; exit 1; }
done
grep -qF -- '- **`filed notes`**' docs/FEATURES.md
grep -qE '/sdlc:intent<br/>calls:.*take-notes, sync' docs/PROCESS.md
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`seed` starts it from the ones kept when the seeds were filed'
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'seed starts it from the ones kept when the seeds were filed'
for f in AGENTS.md plugins/factory/README.md; do
  if tr -s '[:space:]' ' ' < "$f" | grep -qF "the supervisor's design notes of the discussion"; then echo "$f: old text"; exit 1; fi
done
```
