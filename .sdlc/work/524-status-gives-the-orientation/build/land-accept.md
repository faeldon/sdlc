ACCEPT: PASS

## Attempt 1

Held: The report's layout: `t=$(sed -n '/^## Step 3/,/^## Step 4/p' skills/status/SKILL.md | tr -s '[:space:]' ' ') && printf '%s' "$t" | grep -qE '1\. \*\*FOCUS PRIORITIES\*\*.*With no ranked line, leave the part out.*2\. \*\*WHERE THINGS STAND\*\*.*3\. \*\*NEXT FOR YOU\*\*' && printf '%s' "$t" | grep -qF 'a bold line in capitals, with a `---` rule between parts' && printf '%s' "$t" | grep -qF 'Each leads with the exact command' && printf '%s' "$t" | grep -qE "the groups are the board's columns as .status. printed them, .*empty ones left out, then \*\*Next up\*\*"` isn't read-only: `$` outside single quotes
Build: 82ad39e56a584a1c
By: precheck

- held: The report's layout: `t=$(sed -n '/^## Step 3/,/^## Step 4/p' skills/status/SKILL.md | tr -s '[:space:]' ' ') && printf '%s' "$t" | grep -qE '1\. \*\*FOCUS PRIORITIES\*\*.*With no ranked line, leave the part out.*2\. \*\*WHERE THINGS STAND\*\*.*3\. \*\*NEXT FOR YOU\*\*' && printf '%s' "$t" | grep -qF 'a bold line in capitals, with a `---` rule between parts' && printf '%s' "$t" | grep -qF 'Each leads with the exact command' && printf '%s' "$t" | grep -qE "the groups are the board's columns as .status. printed them, .*empty ones left out, then \*\*Next up\*\*"` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 82ad39e56a584a1c

- The report's layout: exit 0, passed
    (no output)
- The order of picks: exit 0, passed
    (no output)
- A patch round is a wait: exit 0, passed
    (no output)
- The side file: exit 0, passed
    (no output)
- Still one call: exit 0, passed
    (no output)
- One layout: exit 0, passed
    (no output)
- The docs: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 031f047dea5efafc
By: train

- The report's layout: exit 0, passed
    (no output)
- The order of picks: exit 0, passed
    (no output)
- A patch round is a wait: exit 0, passed
    (no output)
- The side file: exit 0, passed
    (no output)
- Still one call: exit 0, passed
    (no output)
- One layout: exit 0, passed
    (no output)
- The docs: exit 0, passed
    (no output)
