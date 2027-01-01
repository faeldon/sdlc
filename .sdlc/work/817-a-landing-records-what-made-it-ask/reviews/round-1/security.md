I've finished reading the diff and the key call sites, and found nothing blocking. The review follows.

VERDICT: PASS

## Notes

**Trust boundaries the diff touches, and what each can reach (STRIDE)**

- **`train --begin --signals`, the command line.** A caller could try to fake a landing's recorded kinds (spoofing or tampering).
  - Only `--by autopilot` may pass `--signals`. `_train_begin()` refuses any other `--by` before anything moves.
  - `--by autopilot` is already refused to every process except the loop's children (`by_refusal()` runs first).
  - Each value goes through `signal_kinds_read()`, which takes only `SIGNAL_KINDS` words or `none`. A malformed item, an empty word or a missing `=` becomes `signals: null` with a fixed why.
  - So nothing from the command line reaches the commit message except fixed words. Newlines or `key=value` can't be slipped into the `Sdlc-Landed` line.
- **`LAND_SHOWN` in the git common dir.** It is a same-user state file.
  - `kinds` is checked again when begin reads it. A record that is missing, won't read or has the wrong shape becomes `null` plus a fixed why, never a refusal.
  - `read_shown()` still reads its other keys as before, so `changed`, the preview, `cases_unseen()` and `checks_unshown()` behave the same. Moving the `read_shown()` call earlier in `_train_begin()` reads the same value; it only happens sooner.
- **The train state's member entry, read at commit.** `landed_signals_field()` checks `entry["signals"]` again. It takes `signals_unread` only when it is one of `SIGNALS_WHYS`, otherwise it uses the reader's own why. The commit message can therefore hold only `SIGNAL_KINDS` words, `none`, `unknown` and the four fixed sentences. That meets the rule that nothing recorded names a host, path or person (no information disclosure).
- **Could the landing's own decision get weaker?** This is where an elevation-of-privilege risk would sit, so I checked each dropped read:
  - **R12, `_behind_base()`:** the early return below `bound` uses the same `cfg["land"]["behind"]` read, with the same default, that `land_signals()` compares against (`landing.py:1979` and `:2507`). The shared paths are only read inside `behind[0] >= bound`, so the `behind` signal and its words can't change.
  - **R13, reusing the parts:** `land_signals()` runs the host probe only when `probe and cfg["land"].get("probe")` holds, and the probe runs after `land_parts()`. `change_entry()` reads the parts again under that same condition, or a broader one. It also reads them again when `land_signals()` returned before `land_parts()` (`not parts`). So a probe that edits the checkout never leaves stale parts behind.
  - **R11, `ready(paths=False)`:** nothing on begin's path reads `r["paths"]` or `r["overlaps"]`. `_persons_impacts`, `_member_entry`, `cases_unseen`, `checks_unshown` and `ready_at_begin` read only `change`, `worktree` and `depends_on`. A later reader that did read them would raise `KeyError` and fail closed rather than find them empty. `_take_adds()`, `_candidates_said()`, `cmd_ready()` and `factory.py:8977` still call `ready()` with the default.
- **`_relanded_by_person()` and `_signals_set()`:** the amend still passes `--only` with no paths, so the message alone is rewritten. It runs only where `by=` is already being rewritten (a person's train, `relanded`, not `joined`).
- **Destructive operations:** nothing new deletes, pushes or publishes. The one extra history write is the existing `--only` amend of the change's own landing commit, behind the same guards.
- **Dependencies:** none added.

**Medium, Low and Info findings**

- Low (integrity of the figures only): `SIGNALS_UNREAD_RE` is `^Landing signals unrecorded: .*\n\n` with `re.M`. On a relanding it would remove any paragraph that starts with those words, including one in the change's own Problem sentence that happened to begin that way. This is a harmless edge case and can't be exploited: an author gains nothing by losing their own sentence.
- Info: figures recorded by autopilot come from the loop's own `land-check` reading. Another same-user process that set the autopilot marker could record false kinds. The AGENTS.md map already says `autopilot_running()` is "a guard against inheriting the marker by accident, not a boundary against a same-user process". The only effect would be on retrospective counts, never on whether a landing asks.

- NIT: plugins/factory/scripts/landing.py:3146: `SIGNALS_UNREAD_RE` would be narrower if it matched only the four fixed whys (built from `SIGNALS_WHYS`), so it could never remove an author's paragraph that starts with the same words {robustness S low}

**Done well**

- Untrusted kinds are checked at every boundary where they enter: `LAND_SHOWN`, `--signals` and the member entry. The unread reasons are checked against a closed set before they go in the commit.
- Each read dropped for speed is tied to the exact condition under which its answer was used. The probe case re-reads the parts rather than trusting them.

**What I checked and ran**

- I read `intent.md`, `spec.md`, `decisions.md` and the full diff of `autopilot.py`, `factory.py`, `landing.py`, `parking.py`, `train.py`, `metrics.py` and `retro.py`.
- I searched for readers of `paths` and `overlaps` and for every `ready()` caller, and looked at where the probe and the behind bound are read in `landing.py`.
- The gate record `build/round-1.gate.md` is PASS (`Scope: round`, exit 0). I ran no tests.
