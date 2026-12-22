# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The docs name the skill and the panel

R14: these are words in docs, a prompt and a page, which only an edit taking them back could undo.
Each file is read with its lines joined, so a rewrap can't fail it.

```sh
joined() { tr -s '[:space:]' ' ' < "$1"; }
reference=docs/REFERENCE.md
readme=plugins/factory/README.md
orienting=plugins/factory/prompts/orienting.md
joined AGENTS.md | grep -qE "and the factory's (\`[a-z]+\`,? (and )?)*\`instruct\`" || exit 1
joined "$readme" | grep -qF '/sdlc-factory:instruct' || exit 1
joined "$reference" | grep -qF '/sdlc-factory:instruct' || exit 1
part=$(joined "$orienting" | sed 's/.*### How to check //; s/ ### .*//')
printf '%s' "$part" | grep -qF '/sdlc-factory:instruct' || exit 1
if printf '%s' "$part" | grep -qF 'Words about the queue'; then exit 1; fi
for file in AGENTS.md "$readme" "$reference" "$orienting" scripts/board.html; do
  if joined "$file" | grep -qF 'Focus priorities'; then exit 1; fi
done
```
