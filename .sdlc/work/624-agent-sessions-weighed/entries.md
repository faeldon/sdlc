# 624-agent-sessions-weighed — entries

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
