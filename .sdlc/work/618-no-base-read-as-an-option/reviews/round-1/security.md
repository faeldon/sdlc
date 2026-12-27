VERDICT: PASS

## Notes

**Trust boundaries and threats.** This change touches two values a person can edit, and git receives both as positional arguments:
- `git.base` in `.sdlc/config.toml`, plus the copy of it on the base branch.
- `base` in the spike's `state.json`.

The threat is tampering: a value starting with `-` that git reads as an option, such as `--output=<path>` on `git log` or `git diff`, which writes a file the person didn't ask for. The change adds no new spoofing, information-disclosure, denial-of-service or privilege paths.

**Core (`scripts/sdlc.py`)**
- `_resolve_trunk()` checks a configured base through `_base_name_refusal()`. It refuses a leading `-` before running anything. Otherwise it accepts the name only if `git check-ref-format --branch <name>` gives it back unchanged, which also refuses `@{-1}` and other names git expands.
- A refused base resolves to `None`, so every later caller sees "no base branch", the same as unset. No git call after resolution receives the value. It never falls back to the detected branch, as the intent's open question recommends.
- Every `cfg["git"]["base"]` reader I grepped uses the resolved value, including `_config_at()`'s callers and `pull_review.py`, which overwrites `at["git"]["base"]` with the resolved trunk. None reads the raw TOML value.
- The cache is keyed by name alone. That is sound: the answer doesn't depend on the repo except for names like `@{-1}`, and those are always refused by the "unchanged" comparison. When git is missing, the name is refused, which is the safe side.

**Factory spike (`plugins/factory/scripts/factory.py`)**
- `_spike_state()` now accepts `base` only as a full lowercase hex object id. It uses `re.fullmatch`, so a trailing newline doesn't get through, and the tests pin that case.
- Both places git received `state["base"]` positionally are covered: the resume's `worktree add` and `_spike_drop_branch()`'s `git log`. When the state reads as none, `--begin` starts afresh from the base tip it reads itself, and `--end`/`--drop` refuse.
- The other values in the state (`branch`, `worktree`) still come from `_spike_names(seed)`, not from the file (602's R17).

**Checked and ran**
- I read the full diff, the intent and the round-1 gate record: PASS on both attempts, `Scope: round`. There is no `spec.md` (Tier 1) and no `decisions.md`.
- In a scratch repo, I ran `git rev-parse --verify -q` on `--output=…`, `-p`, `--all` and `--no-flags`. All exit 1 and no file is written.
- That matters for one place this change doesn't touch. The factory's `_base_tip()` (`factory.py:1587`) still reads `git.base` straight from the TOML. But its only use of the raw value is `rev-parse --verify -q`, which refuses option-shaped values, so it falls back to `main` and git never sees the option. It isn't exploitable, so I've raised no CHANGE.

**Info (no fix needed for security)**
- The factory's `_base_tip()` quietly falls back to `main` when `git.base` is invalid, while core now refuses. A factory build could therefore start on `main` and only be refused at landing, when core's ship and close run. That is a consistency issue, not a vulnerability. Worth a separate seed if the person wants the two to agree.

**Done well**
- Both checks sit where each value is read, rather than at each call that uses it, so a new git call can't miss them.
- The tests check that no `--output` file appears, not just that the command was refused. The spike `--end` test even creates the directory git would need to write into, so the check really runs.
