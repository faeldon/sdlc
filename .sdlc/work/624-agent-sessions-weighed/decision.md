DECISION: READY

**Why:** This is a docs-only evaluation. It adds `evaluation.md`, seven `keep` markers on the `factory` entry in `docs/FEATURES.md`, and a short README paragraph that points to change 624. The verdict is Keep, as the intent requires, and no code changed. Both reviewers passed it, the gate was green, and the two nits are filed as minor.

**Open items**
- None. The code and docs reviewers each left only a low-value nit, and `findings.md` has both as minor.

**Decisions to confirm**
- None. There is no `decisions.md`.

- SHOWN: Verdict Keep, with seven overlap markers (`cli:agents`, `cli:stop`, `flag:--bg`, `tool:SendMessage`, `tool:ListAgents`, `tool:TaskStop`, `tool:Monitor`) — a person can see which built-ins were weighed and kept.
- SHOWN: The docs reviewer didn't read `evaluation.md` for correctness, so the README's claims about the built-ins weren't checked against it — a skim of the README paragraph beside `evaluation.md` closes that.

- PERSON: Run the paid probe from `evaluation.md`'s *Cost* section. It settles whether `claude --bg` takes `-p` with `--output-format stream-json`, and what it costs against `factory.py agent`'s own call. The person runs it, since an agent doesn't run a paid comparison.

**For the person at ship:** Start with `plugins/factory/README.md` (the new paragraph near line 1258) and `docs/FEATURES.md` (the `factory` entry). No published interface is touched, and the intent's *Contracts* section says none.

- IMPACT: none — only documentation and feature-map markers changed, so nothing anyone receives behaves differently.

- UNDONE: [idea] Run the paid probe in `evaluation.md`'s *Cost*: does `claude --bg` take `-p` with `--output-format stream-json`, and does its cost differ from `factory.py agent`'s own call? It settles whether a wrap of the session start could ever keep the stream. → seed: Probe whether `claude --bg` can keep the stream-json output and what it costs
- UNDONE: [idea] Let `sweep` or the board show `claude agents --json`'s live sessions beside the factory's busy locks, read-only: a second witness that a step's session is still running, by its `sessionId` against `runs/<agent>.sessions`. → seed: Show `claude agents --json` live sessions beside busy locks in sweep or the board
- UNDONE: [idea] Offer a stop for one running agent session, as `claude stop` gives for a background one: today only the three-hour `AGENT_TIMEOUT` or a train's `--cancel` ends one early. → seed: Stop one running agent session without waiting for the timeout or a train cancel
