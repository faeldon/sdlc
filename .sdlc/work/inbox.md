# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-27-11] [idea] Probe whether `claude --bg` can keep the stream-json output and what it costs

Left undone by 624-agent-sessions-weighed, carried forward when it landed: [idea] Run the paid probe in `evaluation.md`'s *Cost*: does `claude --bg` take `-p` with `--output-format stream-json`, and does its cost differ from `factory.py agent`'s own call? It settles whether a wrap of the session start could ever keep the stream.
See .sdlc/work/624-agent-sessions-weighed/notes.md in its commit.
Raised 2026-12-27.

## [2026-12-27-12] [idea] Show `claude agents --json` live sessions beside busy locks in sweep or the board

Left undone by 624-agent-sessions-weighed, carried forward when it landed: [idea] Let `sweep` or the board show `claude agents --json`'s live sessions beside the factory's busy locks, read-only: a second witness that a step's session is still running, by its `sessionId` against `runs/<agent>.sessions`.
See .sdlc/work/624-agent-sessions-weighed/notes.md in its commit.
Raised 2026-12-27.

## [2026-12-27-13] [idea] Stop one running agent session without waiting for the timeout or a train cancel

Left undone by 624-agent-sessions-weighed, carried forward when it landed: [idea] Offer a stop for one running agent session, as `claude stop` gives for a background one: today only the three-hour `AGENT_TIMEOUT` or a train's `--cancel` ends one early.
See .sdlc/work/624-agent-sessions-weighed/notes.md in its commit.
Raised 2026-12-27.

## [2026-12-27-14] [idea] The groom takes over the themes pass and asks the person to rank the unranked seeds

`/sdlc:idea --groom` also proposes a theme for every idea and bug that has none, not only the
seeds whose code moved, so `--themes` and its status nudge can go: one pass, one question, one
commit for the register. It lists the seeds under *Needs a decision* with their evidence for the
person to rank, and never sets a priority the person didn't give.
Theme: register
Raised 2026-12-27.

## [2026-12-27-16] [idea] tune lists autopilot's signal-kind and pushed/stacked risk weights

Left undone by 616-factory-tunes-its-settings, carried forward when it landed: `tune` lists `autopilot.risk_weights.<k>` for `RISK_WEIGHTS`' keys alone, as R2 says, but `autopilot_config()` also takes a weight for every landing signal kind (`RISK_OTHER` by default) and for the `pushed` and `stacked` factors (`RISK_FACTORS`). A host setting one of those sees no key for it in `tune`. Listing them would need R2 widened.
See .sdlc/work/616-factory-tunes-its-settings/notes.md in its commit.
Raised 2026-12-27.

## [2026-12-27-17] [idea] The factory's tune and the retrospective point to each other's tune

Left undone by 625-tunes-are-pointed-to, which shipped the retrospective's pointer to `/sdlc:setup tune` alone, since `/sdlc-factory:tune` (616) wasn't on its base. `/sdlc-factory:tune` should end its report by naming `/sdlc:setup tune` when `sdlc.py tune` holds figures for the core keys that shape a factory run (`commands.check`, `commands.round_check`, `commands.land_rest`, `[review] sensitive`), saying which, read through `sdlc-path` and never editing `.sdlc/config.toml`. The retrospective's process pass should name `/sdlc-factory:tune` too when the setting its figures argue against is a `.sdlc/factory.toml` key.
Theme: retro
Raised 2026-12-27.

## [2026-12-27-18] [idea] train put-back refuses naming the round's code edits, or carries them

Left undone by 614-train-patches-faults-together, carried forward when it landed: `train._put_back()` ignores `landing._amend_record()`'s refusal. A change whose train round left code edits outside its folder (a round stopped on its third red gate, or ejected while running) keeps `runs/land-step.md` dirty, and `git reset --keep` refuses: `--eject` exits "couldn't put <change> back", and `--stop` reports it as a problem (581's own running-round case asserts only its exit). This predates 614; 614's R11 test ejects before the builders run, so it never meets it. Worth a change of its own: refuse naming the round's edits, or carry them.
See .sdlc/work/614-train-patches-faults-together/notes.md in its commit.
Raised 2026-12-27.

## [2026-12-27-20] [idea] The landing's yes runs the skills' cases

`/sdlc-factory:land` runs a change's skills' cases before its question (`skills/land/cases.md`,
Step 1), behind a prompt of their own, so a batch with cases in scope asks twice: once for the
paid run, once to land. The landing's one yes should cover the run: the question shows the
cases and their cap, the yes runs them, and the train goes on when they pass; a case that fails
stops that change and shows it, so nothing lands on a failure nobody saw.
Theme: landing
Raised 2026-12-27.
