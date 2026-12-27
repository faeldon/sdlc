ACCEPT: PASS

## Attempt 1

Verdict: PASS
Build: 3760efe5cf4ccb90

- The docs name joining mid-train: exit 0, passed
    (no output)

## Attempt 2

Verdict: PASS
Build: 9bfadbe07f5ca2d7

- The docs name joining mid-train: exit 0, passed
    (no output)

## Attempt 3

Held: The docs name joining mid-train: `tr -s '[:space:]' ' ' < plugins/factory/agents/marshal.md | grep -qF 'ADD: <change>' && tr -s '[:space:]' ' ' < plugins/factory/agents/marshal.md | grep -qF 'a clear, newly ready one' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'ADD: <change>: <outcome>' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'by=auto joined=mid-train' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'run_records.train_next()' && tr -s '[:space:]' ' ' < plugins/factory/skills/land/resume.md | grep -qF "exit JSON's \`joined\`" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Sdlc-Landed: by=auto joined=mid-train' && tr -s '[:space:]' ' ' < scripts/metrics.py | grep -qF 'carries `joined=mid-train` right after'` isn't read-only: `<` outside single quotes
Build: e21ff74cd2714a86
By: precheck

- held: The docs name joining mid-train: `tr -s '[:space:]' ' ' < plugins/factory/agents/marshal.md | grep -qF 'ADD: <change>' && tr -s '[:space:]' ' ' < plugins/factory/agents/marshal.md | grep -qF 'a clear, newly ready one' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'ADD: <change>: <outcome>' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'by=auto joined=mid-train' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'run_records.train_next()' && tr -s '[:space:]' ' ' < plugins/factory/skills/land/resume.md | grep -qF "exit JSON's \`joined\`" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Sdlc-Landed: by=auto joined=mid-train' && tr -s '[:space:]' ' ' < scripts/metrics.py | grep -qF 'carries `joined=mid-train` right after'` isn't read-only: `<` outside single quotes

## Attempt 4

Verdict: PASS
Build: e21ff74cd2714a86

- The docs name joining mid-train: exit 0, passed
    (no output)

## Attempt 5

Verdict: PASS
Build: e90a03fad3028d6e
By: train

- The docs name joining mid-train: exit 0, passed
    (no output)
