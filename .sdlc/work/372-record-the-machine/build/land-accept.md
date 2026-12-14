ACCEPT: PASS

## Attempt 1

Held: The machine line is documented: `doc=$(awk '/^"""/{n++} n<2' scripts/metrics.py) && metrics=$(awk '/^## /{on = ($0 == "## Metrics")} on' docs/REFERENCE.md) && retro=$(awk '/^## /{on = ($0 == "## Retrospectives")} on' docs/REFERENCE.md) && printf '%s' "$doc" | grep -q 'Sdlc-Machine' && printf '%s' "$metrics" | grep -q 'Sdlc-Machine' && for word in Sdlc-Machine by_class gates.mix core_seconds cpu_per_run; do printf '%s' "$retro" | grep -q "$word" || exit 1; done` isn't read-only: `$` outside single quotes
Build: 2eaae1303ca4ba02
By: precheck

- held: The machine line is documented: `doc=$(awk '/^"""/{n++} n<2' scripts/metrics.py) && metrics=$(awk '/^## /{on = ($0 == "## Metrics")} on' docs/REFERENCE.md) && retro=$(awk '/^## /{on = ($0 == "## Retrospectives")} on' docs/REFERENCE.md) && printf '%s' "$doc" | grep -q 'Sdlc-Machine' && printf '%s' "$metrics" | grep -q 'Sdlc-Machine' && for word in Sdlc-Machine by_class gates.mix core_seconds cpu_per_run; do printf '%s' "$retro" | grep -q "$word" || exit 1; done` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 2eaae1303ca4ba02

- The machine line is documented: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: e3a8241df69c8dd3
By: train

- The machine line is documented: exit 0, passed
    (no output)
