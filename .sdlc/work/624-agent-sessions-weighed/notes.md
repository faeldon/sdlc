# Notes

> Seeds the evaluation proposes, each an unticked line for the landing to file.

## Seeds

- [x] [idea] Run the paid probe in `evaluation.md`'s *Cost*: does `claude --bg` take `-p` with `--output-format stream-json`, and does its cost differ from `factory.py agent`'s own call? It settles whether a wrap of the session start could ever keep the stream. → seed: 2026-12-27-11
- [x] [idea] Let `sweep` or the board show `claude agents --json`'s live sessions beside the factory's busy locks, read-only: a second witness that a step's session is still running, by its `sessionId` against `runs/<agent>.sessions`. → seed: 2026-12-27-12
- [x] [idea] Offer a stop for one running agent session, as `claude stop` gives for a background one: today only the three-hour `AGENT_TIMEOUT` or a train's `--cancel` ends one early. → seed: 2026-12-27-13
