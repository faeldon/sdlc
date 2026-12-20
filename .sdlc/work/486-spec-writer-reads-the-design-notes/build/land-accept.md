ACCEPT: PASS

## Attempt 1

Held: R13: the build skill's seed steps write, show and correct the design notes: `f=plugins/factory/skills/build/SKILL.md t=$(tr -s '[:space:]' ' ' < "$f") printf '%s' "$t" | grep -qF 'When the seed was designed in discussion with the person beyond what its register entry says, also `Write` `<folder>/notes.md`, before S3 and S4, in prose' && printf '%s' "$t" | grep -qF 'the decisions and why, the options turned down and why, examples (a rendered output, a sample), and the person'"'"'s words where they matter' && printf '%s' "$t" | grep -qF 'A seed with nothing discussed has none.' && printf '%s' "$t" | grep -qF 'with `start`'"'"'s `notes.exists`, the design notes shown whole, beside the draft intent, named as the supervisor'"'"'s reading of the talk and not the person'"'"'s words' && printf '%s' "$t" | grep -qF '`edit the intent` may correct the notes too' && printf '%s' "$t" | grep -qF '; the design notes were corrected: <what changed>`' && printf '%s' "$t" | grep -qF '`intent.md`, `<folder>/notes.md` and `<folder>/decisions.md` are the only files this session writes before the yes'` isn't read-only: `$` outside single quotes
Build: 77b7042320b41d82
By: precheck

- held: R13: the build skill's seed steps write, show and correct the design notes: `f=plugins/factory/skills/build/SKILL.md t=$(tr -s '[:space:]' ' ' < "$f") printf '%s' "$t" | grep -qF 'When the seed was designed in discussion with the person beyond what its register entry says, also `Write` `<folder>/notes.md`, before S3 and S4, in prose' && printf '%s' "$t" | grep -qF 'the decisions and why, the options turned down and why, examples (a rendered output, a sample), and the person'"'"'s words where they matter' && printf '%s' "$t" | grep -qF 'A seed with nothing discussed has none.' && printf '%s' "$t" | grep -qF 'with `start`'"'"'s `notes.exists`, the design notes shown whole, beside the draft intent, named as the supervisor'"'"'s reading of the talk and not the person'"'"'s words' && printf '%s' "$t" | grep -qF '`edit the intent` may correct the notes too' && printf '%s' "$t" | grep -qF '; the design notes were corrected: <what changed>`' && printf '%s' "$t" | grep -qF '`intent.md`, `<folder>/notes.md` and `<folder>/decisions.md` are the only files this session writes before the yes'` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 77b7042320b41d82

- R13: the build skill's seed steps write, show and correct the design notes: exit 0, passed
    (no output)
- R14: the build and spec skills write the notes for an open change, and show them: exit 0, passed
    (no output)
- R15: the spec-writer reads the notes and accounts for each decision, with no Write: exit 0, passed
    (no output)
- R16: the README, AGENTS.md and the four functions' docstrings name the notes: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 101ab5178f444fca
By: train

- R13: the build skill's seed steps write, show and correct the design notes: exit 0, passed
    (no output)
- R14: the build and spec skills write the notes for an open change, and show them: exit 0, passed
    (no output)
- R15: the spec-writer reads the notes and accounts for each decision, with no Write: exit 0, passed
    (no output)
- R16: the README, AGENTS.md and the four functions' docstrings name the notes: exit 0, passed
    (no output)
