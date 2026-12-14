VERDICT: PASS

## Notes

- NIT: docs/CONTRIBUTING.md:96: "That variable is the suite's own switch" now follows the sentence about `SDLC_NO_CPU_READING` but was written about `SDLC_NO_MEMORY_READING`, so it reads as covering only the CPU one; say "Both variables are the suite's own switches" {docs S low}
- NIT: docs/REFERENCE.md:318: "starts once those cores fit under the usable cores" leaves out that a step alone in the pool, and a check inside an agent's session, never wait on cores; the factory README says both, so a few words or a pointer to it would do {docs S low}

**Done well**
- All three round-1 nits are fixed:
  - `AGENTS.md` now names `status`'s `Machine` line.
  - `CONTRIBUTING.md` covers `SDLC_NO_CPU_READING` and `real_cpu`.
  - `REFERENCE.md` lists `admitted` among the `machine-use.jsonl` fields.
- The docs now separate the slot weight (measured fit) from `SDLC_CPUS` (still the fixed weight). They also no longer claim that fit-admitted steps fill the machine only once.
- The nested-check exemption, and the rule that a lighter step never overtakes a waiting one on CPU, are both in the factory README and match the code in `machine_slots()`.
- The `Machine` line, board strip and `cores busy` wording in `REFERENCE.md` match the diffs to `sdlc.py` and `board.html`.

**What I read**
- **Change records:** `decisions.md` and my round-1 nits as the prompt quotes them.
- **Diffs:** `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`, `factory.py`, `factory_records.py`, `sdlc.py`, `board.html`, `conftest.py` and `pyproject.toml`.
- **Docs:** I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for statements the change could have made false, and found none. I didn't reread them end to end.
- **Commands:** `git status`, `git diff`, `grep`, `cat` and `ls` only; no tests or gate.
- **Not read:** the `tests/test_machine.py` diff, and `intent.md` and `plan.md`. `spec.md` and the round-2 build report were too long to display, and I saw only the start of the spec.
