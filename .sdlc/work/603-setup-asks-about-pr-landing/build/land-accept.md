ACCEPT: PASS

## Attempt 1

Held: Setup asks the landing question: `f=skills/setup/drafts.md t=$(tr -s '[:space:]' ' ' < "$f") grep -qF 'scripts/sdlc.py pr-check --setup' "$f" && printf '%s' "$t" | grep -qF 'Should changes land through pull requests on GitHub, opened and merged there, rather than here? (local / pr)' && printf '%s' "$t" | grep -qF 'on a first setup where the person picked GitHub, or whenever `readiness`'"'"'s `land` item says `not chosen`; never on a repo tracked locally' && printf '%s' "$t" | grep -qF 'a null one as `unknown (<its why>)`' && printf '%s' "$t" | grep -qF '`requires pull requests: yes / no`' && printf '%s' "$t" | grep -qF '`owned by an organisation: yes / no`' && printf '%s' "$t" | grep -qF 'people with commits on <base> in the last <days> days' && printf '%s' "$t" | grep -qF 'Propose `recommend`, with `recommend_why`; when it is null, propose no answer'` isn't read-only: `$` outside single quotes
Build: f6981fc03983b41c
By: precheck

- held: Setup asks the landing question: `f=skills/setup/drafts.md t=$(tr -s '[:space:]' ' ' < "$f") grep -qF 'scripts/sdlc.py pr-check --setup' "$f" && printf '%s' "$t" | grep -qF 'Should changes land through pull requests on GitHub, opened and merged there, rather than here? (local / pr)' && printf '%s' "$t" | grep -qF 'on a first setup where the person picked GitHub, or whenever `readiness`'"'"'s `land` item says `not chosen`; never on a repo tracked locally' && printf '%s' "$t" | grep -qF 'a null one as `unknown (<its why>)`' && printf '%s' "$t" | grep -qF '`requires pull requests: yes / no`' && printf '%s' "$t" | grep -qF '`owned by an organisation: yes / no`' && printf '%s' "$t" | grep -qF 'people with commits on <base> in the last <days> days' && printf '%s' "$t" | grep -qF 'Propose `recommend`, with `recommend_why`; when it is null, propose no answer'` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: f6981fc03983b41c

- Setup asks the landing question: exit 0, passed
    (no output)
- A refused pr writes nothing: exit 0, passed
    (no output)
- Either answer is written: exit 0, passed
    (no output)
- No bare pr-check offer: exit 0, passed
    (no output)
- The docs name the landing question: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 077f01f6eded0078
By: train

- Setup asks the landing question: exit 0, passed
    (no output)
- A refused pr writes nothing: exit 0, passed
    (no output)
- Either answer is written: exit 0, passed
    (no output)
- No bare pr-check offer: exit 0, passed
    (no output)
- The docs name the landing question: exit 0, passed
    (no output)
