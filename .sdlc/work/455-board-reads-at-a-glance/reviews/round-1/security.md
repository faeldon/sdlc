VERDICT: PASS

## Notes

**Trust boundaries the diff touches.** The board reads files in the change folders and history on the base branch, then renders the results on a page served on `127.0.0.1`. The change adds five new inputs, all from the repo or the git common dir:
- `runs/session-start.jsonl`, read for the builder's model and effort
- the `SINCE:` line in `runs/held.md`
- the `opened:`/`created:` lines in `intent.md`
- the `DEPTH:` line in `runs/step.md`, at each `Close` commit's parent via `git show`
- a bug's `Severity` field in the register

A same-user process could tamper with any of these, but it can already do more than that, so no new boundary is crossed. I checked each new input with STRIDE:

- **Tampering and injection.** Every new value reaches the page through `h()`, which puts strings in text nodes and sets attributes one at a time with `setAttribute`. The new `svgEl()` builder (`scripts/board.html:514`) uses `createElementNS` and `setAttribute` and parses no markup. Its geometry comes only from the fixed `ICONS` table (`board.html:694`). The values that do come from the state are:
  - the icon name, which only looks up `ICONS` (an unknown name draws nothing) and becomes a class name
  - the `aria-label`, a text attribute
  
  There is no `innerHTML`, `insertAdjacentHTML`, `outerHTML` or `DOMParser` anywhere in the page. The only inline `style` built from data is the CPU bar's width (`board.html:712`). It is a `Math.round`/`Math.min` number from the machine reading, so a bad value gives `NaN%`, not injected CSS.
- **The `git show` path.** `history_samples()` reads `runs/step.md` with the same `f"{sha}^:{work}/{name}/…"` object path the existing `costs.jsonl` read uses. The value is an argv element of a git call, never a shell string.
- **Information disclosure.** The new `/state.json` fields are the waited seconds, their source, the opened stamp, size, model and effort, the `startable` count and the bug severity. These are display values from the repo's own records. There are no secrets, paths or personal data, and the server is unchanged: still `127.0.0.1` only, with the existing CSP, `nosniff` and `no-store` headers.
- **Spoofing a verdict.** The new `round_gate()` (`scripts/factory_records.py:455`) reads a gate verdict only while the records ledger vouches for it. With no ledger, or an unvouched record, it returns None, so a gate file written in a worktree never shows green. `builder_model()` says it decides nothing, and nothing reads it as a verdict.
- **Clipboard.** `copyable()` copies the same command it shows in its `<code>`, as before. The feedback now goes to `aria-label`, `title` and the live region, via `setAttribute` and `textContent`.
- **Denial of service.** `_waited_since()` calls `date.fromisoformat` only on the text `_opened()` already parsed, so a hand-edited `opened:` can't make it raise. `_size()` and `_opened()` run inside the existing `read()` guard, which turns a failed read into a default rather than a 500.
- **Writes, dependencies, secrets.** The change adds no write, command, config key or dependency. The new fixture `session-start.jsonl` holds only a fake session id and model name.

**The person's direction (R1, D3).** `waitWords()` (`board.html:1249`) renders "lands after" and "paused · starts/asks when they land" as text nodes, so the new words carry no security weight.

**What is done well.** The SVG builder keeps the page's rule that every node is built by name, and says so in its docstring. The landing rounds' gate verdicts go through the records ledger rather than being trusted as files. `opened_at` moved out of `closing.py` into `sdlc.py` without any change in behaviour.

**What I checked and ran.**
- Read `intent.md`, `decisions.md` and `build/round-1.gate.md`. The gate passed: `./check.sh --round`, scope round, exit 0.
- Read the diff of `scripts/board.py`, `scripts/factory_records.py`, `scripts/sdlc.py` and `scripts/closing.py`, and the new fixture.
- Searched every added line of `scripts/board.html` for DOM, URL and style sinks, and read `h()`, `svgEl()`, `icon()`, `ICONS`, `copyable()`, the copy handler and `waitingRows()`/`waitWords()`.
- I ran only read-only `git diff`, `grep` and `sed`, and not the gate.
