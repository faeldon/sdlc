ACCEPT: PASS

## Attempt 1

Held: The Architecture section runs to about 300 lines, no block over 20: `arch() { awk '/^## Architecture$/{f=1} /^## Invariants the tests enforce$/{f=0} f' "$1"; } lines=$(arch AGENTS.md | wc -l) longest=$(arch AGENTS.md | awk 'BEGIN{RS="";FS="\n"} {if (NF > m) m = NF} END {print m}') test "$lines" -le 310 && test "$longest" -le 20` isn't read-only: `(` outside single quotes
Build: 82f30efbcc1adeea
By: precheck

- held: The Architecture section runs to about 300 lines, no block over 20: `arch() { awk '/^## Architecture$/{f=1} /^## Invariants the tests enforce$/{f=0} f' "$1"; } lines=$(arch AGENTS.md | wc -l) longest=$(arch AGENTS.md | awk 'BEGIN{RS="";FS="\n"} {if (NF > m) m = NF} END {print m}') test "$lines" -le 310 && test "$longest" -le 20` isn't read-only: `(` outside single quotes

## Attempt 2

Verdict: PASS
Build: 82f30efbcc1adeea

- The Architecture section runs to about 300 lines, no block over 20: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 0baf3cd08124ec41
By: train

- The Architecture section runs to about 300 lines, no block over 20: exit 0, passed
    (no output)
