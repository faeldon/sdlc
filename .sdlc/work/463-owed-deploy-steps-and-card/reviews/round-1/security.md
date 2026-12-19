VERDICT: PASS

## Notes

This change has no Critical or High finding. The one new input is the host deploy's stdout and stderr, and the host chose that command in its base branch's config. That output is now kept as owed steps and a 20-line tail of each stream, and it reaches three places: the close report, `status` (and `status --json`), and the board's new deploy drawer. I also checked the train state file that core now reads. I went through each of these with STRIDE:

- **Tampering or injection on the board:** none. `deployCard`, `deployMeta`, `tailBlock` and `deployView` build every node through `h()`, which adds children as `createTextNode` and attributes with `setAttribute`. `copyable` puts the step into `data-copy` the same way. Every selector built from a change name uses `CSS.escape`. The tail goes into a `<pre>` as text and is never parsed as markup.
- **Information disclosure across origins:** none new. The board still serves `127.0.0.1` only, and `do_GET` checks the `Host` header (`board.py:1395`). So a page in a browser can't rebind DNS to read `/state.json` and the tail now in it.
- **Train state read** (`factory_records.train_order`, `sdlc._train_order`): read only. It parses with `json.loads`, catches `ValueError`, accepts only the shape `read_train()` accepts, and is used only for `name in order`. A local file that won't parse gives `None`, so the board just doesn't offer `/sdlc-factory:land`. Nothing is run or written because of it.
- **Timeout decode** (`_said`): decodes bytes as UTF-8 with `errors="replace"`, so no exception path and nothing tied to Windows.
- **Destructive operations:** none added. The record is still written only under `_main_lock()` at the same two points. `deployed` still removes it, and the board still writes nothing. The deploy still runs once, never retried.

Medium, Low and Info:

- **Low, data kept and shown:** a deploy's output can echo a credential, such as a token in a URL or a printed env value. Before, an owed or failed record kept only `command` or one cut `line`. Now it keeps up to 20 lines of each stream in `.git/sdlc-deploy.json`. Close's report and `status --json` put them into a model session's context, and the board shows them on localhost. The host's own command writes this output, the amount is bounded, and `deployed` removes it. Fix: have `docs/REFERENCE.md`'s deploy section say the tail is kept and shown, so a host keeps secrets out of its deploy's output. A redaction pass would be optional.
- **Info, terminal escapes:** `SDLC-OWED:` steps and tail lines are printed to the terminal raw by `status` and by close's report. A deploy that prints ANSI escape sequences in a marker line would send them to the person's terminal. The host's own command is the only writer, so this is not exploitable from outside the repo. Stripping control characters in `_tail()` and in the step parse would close it.
- **Info, model output:** close's skill now has the model show `deploy.tail`. A deploy that relays remote text, such as a CI log, puts that text into the session. The close skill takes no action after this point but report, so the risk is small.
- NIT: scripts/closing.py:1088: `_tail()` and the `SDLC-OWED:` step parse keep control characters, so ANSI escapes in a deploy's output reach `status` and close's report raw; dropping `\x00-\x1f` (but tab) and `\x7f` would keep the terminal clean {robustness S low}

What's done well:

- The board stays write-free.
- The drawer is built from `/state.json` only, never from a new `/file` route.
- Old records still read through `deploy_steps()`.
- The marker is still read from stdout alone, with stderr kept in its own tail, so a late stderr line can't hide the steps.

What I checked and ran:

- I read `intent.md`, `spec.md`, `build/round-1.gate.md` (GATE: PASS, scope round, exit 0) and the full diff of `closing.py`, `sdlc.py`, `factory_records.py`, `landing.py`, `autopilot.py`, `board.html` and the close and land skills.
- I read `h()` and `copyable()` in `board.html` and the Host check in `board.py`.
- `uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_deploy.py`: 36 passed (`SDLC_CPUS=1`).
- `decisions.md` doesn't exist, so no decision applies.
