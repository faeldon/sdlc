# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The docs say GitHub is read

Prose alone says how often GitHub is asked and what the new lines mean, so only taking the words
back out could fail it.

```sh
joined() { tr -s '[:space:]' ' ' < "$1"; }
says() { joined "$1" | grep -qF -- "$2" || { echo "$1 doesn't say: $2"; exit 1; }; }
never() { if joined "$1" | grep -qF -- "$2"; then echo "$1 still says: $2"; exit 1; fi; }

never docs/REFERENCE.md 'never ask GitHub'
says docs/REFERENCE.md 'sdlc-pull-requests.json'
says docs/REFERENCE.md 'at most once every five minutes'
says docs/REFERENCE.md 'the newest 100'
says docs/REFERENCE.md '`On the remote`'

never AGENTS.md 'read it alone, never the tracker'
says AGENTS.md 'sdlc-pull-requests.json'

says docs/CONTRIBUTING.md '`open_proposals(base, limit, timeout)`'
for key in approved changes_requested behind; do
  says docs/CONTRIBUTING.md "$key"
done

says docs/FEATURES.md 'what GitHub says of it now'
says docs/FEATURES.md "teammate's open pull request"
says skills/status/SKILL.md "GitHub couldn't be read"
says skills/status/SKILL.md 'information, never a step'
says skills/close/SKILL.md 'once it has merged'
never skills/close/SKILL.md 'only close learns that it merged'
```
