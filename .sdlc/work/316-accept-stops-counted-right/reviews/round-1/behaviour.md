VERDICT: PASS

Both outcomes behave as the intent's Approach describes when run through the real `factory.py` and `sdlc.py` commands in throwaway host repos.

**Rerun after a refused commit** (`land --by person`, with a hook refusing the first commit):
- With nothing edited since, the rerun commits, as before.
- With `checks.md` or the code edited since, the rerun is refused with "run factory.py accept 001" and nothing is committed. After `accept` passes, the rerun commits.
- With a check edited so it fails, `accept` fails and the rerun stays refused.
- `land-check` shows the edited check as `passed: false`.

**Which attempts count as stops:**
- A real `train --run` over two changes marked its own run on the stacked change `By: train`.
- Real CLI runs of `accept` under each loop's environment marker wrote `By: autopilot` and `By: train`. A run with no marker wrote no `By:` line.
- A record holding all four kinds of attempt counts 1 stop.
- After a landed train with one person's `accept` and one `precheck`, `retro --report` printed "Accept stops: 1".

## Notes
- **`checks.md`:** the change has none, so there is no acceptance check to predict. There is also no `decisions.md` and no spec (Tier 1).
- **Gate:** the round-1 gate record shows a pass on its second attempt. I did not run the suite again.
- **The two-change train stops at `review` for the second change.** My script edited that change's README after its review snapshot, so the stop comes from my setup. The loop had already run that change's `accept` by then, which is what I was checking.
- **One agent launch from my setup:** on my first run of `train.py`, the train tried to start a real `claude` reviewer session. It failed with "agent not found". The cited rerun puts a stub `claude` first on `PATH`.
- **Autopilot:** I did not run a full `autopilot --run`. I set its marker on `accept` directly.
- **Last call in `e2e.py`:** its "autopilot-marked accept" call is refused because that change had already landed. `auto.py` covers the case instead.
- **Older records:** attempts that a train or autopilot recorded before this change have no `By:` line, so the retrospective still counts them. The intent doesn't ask for them to be reclassified.

## Evidence
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.1T1Sc3wi30/e2e.py
$ PATH=<tmp>/tmp.1T1Sc3wi30/bin:$PATH PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.1T1Sc3wi30/train.py
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.1T1Sc3wi30/auto.py
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_only_a_persons_accept_is_a_stop tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept
