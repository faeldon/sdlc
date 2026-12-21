ACCEPT: PASS

## Attempt 1

Held: The shipped product doc has a Horizon after its Bets: `grep -n '^## ' defaults/PRODUCT.md | tail -2 | tr '\n' ' ' | grep -qE '## Bets .*## Horizon' && awk '/^## Horizon/{f=1} f' defaults/PRODUCT.md | tr -s '[:space:]' ' ' | grep -qF 'Nothing in the plugin counts them'` isn't read-only: `tr` isn't a read-only program the list names
Build: 2996c3b96ce5363c
By: precheck

- held: The shipped product doc has a Horizon after its Bets: `grep -n '^## ' defaults/PRODUCT.md | tail -2 | tr '\n' ' ' | grep -qE '## Bets .*## Horizon' && awk '/^## Horizon/{f=1} f' defaults/PRODUCT.md | tr -s '[:space:]' ' ' | grep -qF 'Nothing in the plugin counts them'` isn't read-only: `tr` isn't a read-only program the list names

## Attempt 2

Verdict: PASS
Build: 2996c3b96ce5363c

- The shipped product doc has a Horizon after its Bets: exit 0, passed
    (no output)
- The retrospective reads the Horizon and never edits it: exit 0, passed
    (no output)
- Setup drafts no Horizon: exit 0, passed
    (no output)
- The reference and the feature map name the Horizon: exit 0, passed
    (no output)
- This repo's product doc holds the autopilot levels in its Horizon: exit 0, passed
    (no output)
- No script reads the Horizon: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 2e56c585c3f1e843
By: train

- The shipped product doc has a Horizon after its Bets: exit 0, passed
    (no output)
- The retrospective reads the Horizon and never edits it: exit 0, passed
    (no output)
- Setup drafts no Horizon: exit 0, passed
    (no output)
- The reference and the feature map name the Horizon: exit 0, passed
    (no output)
- This repo's product doc holds the autopilot levels in its Horizon: exit 0, passed
    (no output)
- No script reads the Horizon: exit 0, passed
    (no output)
