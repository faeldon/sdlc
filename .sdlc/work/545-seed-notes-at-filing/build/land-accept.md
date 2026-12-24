ACCEPT: PASS

## Attempt 1

Held: Filing drafts the notes: `set -e for f in skills/idea/SKILL.md skills/bug/SKILL.md; do t=$(tr -s '[:space:]' ' ' < "$f") for s in 'whether there is more than the entry says' '| A discussion |' 'is obvious | None |' \ 'not trivial | Your own reading' '> From a discussion with the person on' \ "> The supervisor's reading, not discussed; shown in the filing question on" \ 'each get notes that stand alone'; do printf '%s' "$t" | grep -qF -- "$s" || { echo "$f lacks: $s"; exit 1; } done done` isn't read-only: `$` outside single quotes
Build: b6d780240ab55b31
By: precheck

- held: Filing drafts the notes: `set -e for f in skills/idea/SKILL.md skills/bug/SKILL.md; do t=$(tr -s '[:space:]' ' ' < "$f") for s in 'whether there is more than the entry says' '| A discussion |' 'is obvious | None |' \ 'not trivial | Your own reading' '> From a discussion with the person on' \ "> The supervisor's reading, not discussed; shown in the filing question on" \ 'each get notes that stand alone'; do printf '%s' "$t" | grep -qF -- "$s" || { echo "$f lacks: $s"; exit 1; } done done` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: b6d780240ab55b31

- Filing drafts the notes: exit 0, passed
    (no output)
- The question names the notes: exit 0, passed
    (no output)
- Notes follow the commit: exit 0, passed
    (no output)
- A short entry: exit 0, passed
    (no output)
- Who files notes: exit 0, passed
    (no output)
- Intent takes the notes: exit 0, passed
    (no output)
- Spec reads the notes: exit 0, passed
    (no output)
- Build and drop say so: exit 0, passed
    (no output)
- Docs: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: d8952628ee1a0c8b

- Filing drafts the notes: exit 0, passed
    (no output)
- The question names the notes: exit 0, passed
    (no output)
- Notes follow the commit: exit 0, passed
    (no output)
- A short entry: exit 0, passed
    (no output)
- Who files notes: exit 0, passed
    (no output)
- Intent takes the notes: exit 0, passed
    (no output)
- Spec reads the notes: exit 0, passed
    (no output)
- Build and drop say so: exit 0, passed
    (no output)
- Docs: exit 0, passed
    (no output)

## Attempt 4

Verdict: PASS
Build: 6209064ba805da09
By: train

- Filing drafts the notes: exit 0, passed
    (no output)
- The question names the notes: exit 0, passed
    (no output)
- Notes follow the commit: exit 0, passed
    (no output)
- A short entry: exit 0, passed
    (no output)
- Who files notes: exit 0, passed
    (no output)
- Intent takes the notes: exit 0, passed
    (no output)
- Spec reads the notes: exit 0, passed
    (no output)
- Build and drop say so: exit 0, passed
    (no output)
- Docs: exit 0, passed
    (no output)
