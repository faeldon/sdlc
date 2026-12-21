VERDICT: PASS

## Notes

I found nothing Critical or High. The change adds one new trust boundary: the JSON `command` read from a deploy's output. That value is shown to the person but never runs or decides anything.

**Trust boundaries and STRIDE**

- **Deploy output to `person_command`** (`scripts/closing.py` `_stopped()` and `_person_command()`).
  - The source is the host's own `land_deploy` script, which already runs with the person's privileges. The text can't do anything the script couldn't already do.
  - **Tampering:** the outcome comes from the exit code alone. The JSON only adds words to a `waiting` state that the exit code already set.
  - **Input bounds:** only the kept tails are read (20 lines per stream, each cut to 300 characters). Only one key is read, and only when it is a non-empty string inside a JSON object. `json.loads` on a 300-character line can't blow up memory or nesting depth.
  - **Elevation:** nothing runs the value. `sdlc.py` has no subprocess call on it. The R4 test in `tests/test_deploy.py:321-359` sets a `touch` command and checks that the file never appears through close, a close rerun, `status`, `/state.json` and `deployed`.
- **Config to the handover codes** (`_deploy_plan()`).
  - The codes come from `cfg`, which `_config_at()` builds from the base branch's config before the merge. A change therefore can't turn its own failed deploy into `waiting`. R5's test covers this.
  - `_config_at()` passes the value through `_apply_config()`, so the 2–125 check also covers close's own reading. Bools, 1, 126 and above, and anything that isn't a list are refused, so a list can't turn a shell "can't run" exit or a signal into "waiting on you".
- **Board rendering** (`scripts/board.html`).
  - Every new node goes through `h()`. Text goes in as `createTextNode`, and attributes such as `title` (`r.why`) and `data-copy` (`person_command`) go through `setAttribute`. No `innerHTML` is involved, so there is no XSS path.
  - The patch row's `builds` holds ids only, captured by anchored patterns: `D\d+`, `R\d+`, `(land|patch)-\d+` and `[a-z]+`. An answer's words can't reach the card.
- **Model sessions.**
  - `person_command` reaches close's skill session and the supervisor, through the train's stop words. It should be treated as untrusted text there.
  - `skills/close/SKILL.md` says to show it and never run it. The real boundary is that close's `allowed-tools` don't grant arbitrary Bash, so running it would need the person's prompt.
  - The deploy's `tail` lines already reached these sessions before this change, so the exposure is no wider. Info only.
- **Patch-round records** (`run_records.patch_round_rows()`): read-only. Each row needs a ledger-vouched ask record, and the gate verdict is read only when vouched. An unvouched or forged ask record gives no row.
- **Destructive operations:** nothing new deletes or publishes. `deployed` still only removes a record entry, under `_main_lock()`, and is still refused while the deploy runs.

**Low**

- JSON escapes such as `\n` or `\u001b` decode into real control characters in `person_command`. That value is then printed one per line in `status`, close's refusal line and the train's stop. A host script could forge an extra terminal line or an ANSI sequence. The raw tail lines could already carry ESC bytes, and the source is the host's own script, so this is Low.
- NIT: scripts/closing.py:324: `_person_command()` should refuse a `command` that holds control characters (`\n`, `\r`, ESC), as it refuses an empty one, so the one-line `deploy_line()` and the board's copy button never carry a second line or a terminal escape {robustness S low}

**Done well**

- The outcome depends on the exit code only, and the text never decides anything.
- The handover list is read from the pre-merge config, the same place `land_deploy` is read from.
- The 2–125 range keeps exit 1, the shell's 126 and 127, and the signal exits from being read as a handover.
- The ask-record patterns are now defined once, in `run_records.py`, instead of being copied.
- A test checks that the person's command never runs, along every path that reads it.

**What I checked**

- I read `intent.md`, `spec.md`, `decisions.md` (D1 and D2 are open defaults, and I raise nothing against them) and `build/round-1.gate.md` (PASS, `./check.sh --round`, scope round).
- I read the full diff of `scripts/closing.py`, `scripts/sdlc.py`, `scripts/board.py`, `scripts/board.html`, `scripts/run_records.py`, `plugins/factory/scripts/factory.py` and `train.py`, plus the doc and prompt diffs in `skills/close/SKILL.md`, `plugins/factory/prompts/orienting.md`, `plugins/factory/README.md` and `AGENTS.md`.
- I checked `_config_at()`, `h()` and `copyable()` in the source, and grepped `tests/test_deploy.py` for the R3 and R4 tests.
- I ran no tests and didn't run the gate.
