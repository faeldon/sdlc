Second look didn't finish. Showing first-pass findings.

8 findings (8 ungraded):

1. Ungraded `plugins/factory/scripts/landing.py:621`: `land --close` can report a change as released by a hold even when that change has already moved past where a hold applies. `released_by()` skips only dropped changes and those still waiting; it never checks `(tier, stage) in HOLDS`, and `runs/held.md` is never removed. Fix: skip any change whose `t["stage"]` is not plan/design, or whose `(tier, stage)` is not in `HOLDS`, as `status` and the board already do.

   Failure scenario: Change 042 is held on 041 with a plain hold, or with an approving hold that `start` later voided. The person answers the plain `yes` and 042 goes to `stage: build`. When 041 lands, `land --close` and the train's `released` still list 042 (`approves: null`), so the supervisor or person is told to start a build that is already running. An approving record on a building change is also reported, with `starts: false` and a 'past where a hold stands' why.

2. Ungraded `plugins/factory/scripts/factory.py:2290`: Any `start --for build` on an approving hold that isn't ready to start spends the yes for good, even when the only reason is that its waits are still open. `cmd_start()` calls `spend_hold()` whenever `released.starts` is false. Fix: don't void when the only `why` is 'still waits on …', or check that the plan's D5 really means to void in that case.

   Failure scenario: The session that ran `hold --wait` ends. Later the person runs `/sdlc-factory:build 042` to pick it back up while 041 is still open. `start` writes `RELEASED:` and asks the build question, so the approval given with 'build once 041 lands' is lost. When 041 lands later, nothing starts and the next build asks again: the second stop this change was meant to remove.

3. Ungraded `plugins/factory/scripts/factory.py:2260`: A wait that the landing train would absorb blocks the release and, through `cmd_start`, spends the yes. This happens if the overlapping change opened after the yes. `release_state()` treats any `waits_on` entry not in `HELD:`/`SEEN:` as 'a new wait the yes didn't weigh' whenever `start.hold` is set, and `start.hold` is set for overlaps with `hold` false too. Fix: count only waits with `w["hold"]` true as new, or check this against the intended R5 wording.

   Failure scenario: Change 042 is held on 041. Before 041 lands, change 045 opens and touches nearby files but not the same code (`hold: false`). When 041 closes, release_state reports `starts: false`, `start` voids the hold and asks the person again, even though the train would absorb 045.

4. Ungraded `plugins/factory/scripts/factory.py:5651`: `hold --wait` keeps polling for up to about two hours for a hold that approves nothing. `hold_wait()` loops while `held_record()` exists and deps wait, but `held_record()` returns spent (`RELEASED:`) and plain records too. Fix: break when `held_approves(folder)` is None, or document that --wait also serves plain holds.

   Failure scenario: `start` voids an approving hold (D5) while its deps are still open, and the skill or person then runs `hold 042 --wait`. It sleeps in 30s steps until 041 lands or 6600s pass, then prints `released: null`. The background command was waiting for a release that can never happen.

5. Ungraded `plugins/factory/scripts/factory.py:5795`: Re-running an approving hold whose seen overlaps have changed rewrites the record with a fresh `SINCE:`. `SEEN:` is computed from `waits_on()` when the hold is written, not from what the question showed. Fix: pass the overlaps the question named (from `start`'s `waits_on`) instead of recomputing them in `cmd_hold`, or refuse when they differ.

   Failure scenario: Start shows overlaps 046 and 047. Before the person answers, 047 closes and 048 opens as a non-holding overlap. `hold --approves build` records `SEEN: 046, 048`, a change the person never saw, so 048 never blocks the release.

6. Ungraded `plugins/factory/scripts/factory.py:1489`: The digest that `--run` and release compare is taken from the base branch's config. The build question and preview the person approved are built from the checkout's `load_config(root)`. Fix: if this is meant (plan D4), say so in the question. Otherwise build the question's run fields from `_run_fields()` so the person sees the run the digest stands for.

   Failure scenario: A change edits `.sdlc/factory.toml` (for example `rounds = 1`). Start's question names one round, while the RUN digest records the base branch's three rounds. The released run uses settings the question never named.

7. Ungraded `scripts/sdlc.py:6038`: `status` and the board say a held change 'starts its approved run, with no question', and they say so even when the release would stop and ask. `held_step()` relies on `held_approves()` alone, which reads `APPROVES:` without checking the vouch, the digest or dropped waits. For a `spec` hold it also says 'builds' when only the spec-writer runs. Fix: word the step by `approves` (spec vs build) and make it conditional, e.g. 'starts its approved run unless something changed'.

   Failure scenario: A Tier 2 hold with `APPROVES: spec`, after its waits close, shows '/sdlc-factory:build 043 starts its approved run, with no question'. The build only drafts the spec and then asks. Likewise, after the base config changes, the board promises no question but `start` asks one.

8. Ungraded `plugins/factory/scripts/factory.py:2292`: When `cmd_start` voids a hold whose record is not vouched, `spend_hold()` writes a fresh ledger vouch for that record's text. The record can be one an agent edited by hand. Fix: in `spend_hold`, skip or refuse the vouch when `vouched()` is false for the record as it stands.

   Failure scenario: A hand-edited `runs/held.md` (not vouched) gets `RELEASED:` appended and vouched. The ledger now vouches for content the script never wrote, including any forged lines such as `SEEN:` that come before the stamp.