DECISION: ESCALATE

**Why:** Round 2 passed in all seven reviews, and the four findings kept from round 1 (F3 to F6) are marked fixed. The only blocker is D1. Whether a sensitive path gets a security read in a patch round is a policy call about `[review] sensitive`. The diff also touches the sensitive paths `landing.py` and `train.py`, so I can't settle it or carry it with CONFIRM.

**Open items:**
- None. Round 2 has no unresolved CHANGE. F10, F11, F13 and F14 are minor nits, and F12 is recorded.

**Decisions to confirm:**
- ESCALATED: D1: This is a policy call about what `[review] sensitive` promises. Today a due patch round, or a train round that fixes a red gate, gets no security read even when the builder edits a sensitive path. Adding security costs one session on the rare sensitive patch. The records show 0 kept in 41 patch rounds, but they don't measure sensitive paths. Only the person can choose between the spec's behaviour, security on a sensitive path, and the full panel there.
  - OPTION: yes, add security (when it is in the panel) to any due round that touches a sensitive path — keeps `[review] sensitive`'s promise for code written after the landing's yes. It costs one session on the rare sensitive patch.
  - OPTION: no, as the spec has it — cheapest, and a sensitive path's patch is then judged by the gate alone.
  - OPTION: the full panel on a sensitive path, the raised roles otherwise — closest to today's behaviour on the risky case, but it costs the most there.
  - WHY: The default is yes. `[review] sensitive` exists so that risky paths are never judged by the gate alone.

**Every other reason I escalate for:**
- ESCALATED: look: `landing.py` and `train.py` round rules R5 to R7 — a sensitive-path patch round with no security read. This is D1's choice, shown as its own look so the person decides it in `/sdlc-factory:decide`.
  - RISK: medium: builder code on a sensitive path could land after the yes with only the gate behind it.

**What the person should see at the landing:**
- SHOWN: D2: the round gate ran locally, because the gate mirror's `.github/workflows/gate.yml` differs from this tree's. The mirror's Actions budget runs out about 2026-12-29 and needs about $122 to reach 2027-01-01 — this is a finding that asks nothing of the build.
- SHOWN: F12, a security nit recorded as robustness: unlink each wanted PNG before shooting, so a planted file can't stand in for a shot whose command wrote nothing — it is in `findings.md` and not blocking.

**A check only the person runs:**
- PERSON: after landing, check the board's landing card for a UI or UX review left out, since it reads `LEFT-OUT:` only while the step record carries it — the person who lands it.

**For the person at ship:**
- Start with `plugins/factory/scripts/factory.py` (`record_ui_left_out()`, `shots_left_out()`), `landing.py` (`land_parts()`, `_rounds_at_depth()`) and `train.py`, where the R5 to R7 rules sit.
- The round-1 forgery fixes (F3, F4) are covered by tests.
- No published interface the person hasn't approved is touched, as far as the reviews show.

- IMPACT: patch — the factory runs reviews where they catch, and a UI or UX review is left out when the screenshots match the base set. This only changes which reviews run, and nothing a holder of the previous release has to do.

**Each undone item's disposition:**
- UNDONE: The board's landing card names the review it left out only while the step record carries `LEFT-OUT:`; once `land --close` writes its own step, the past row shows plain `review`. A later change could keep the left-out names on the closed card too. → seed: Keep left-out review names on the board's closed landing card
- UNDONE: `tests/test_train.py` drives most landing reviews on full-depth fixtures; after R1 those that need a landing review opt into the light depth (`_three(..., light=True)`, `LIGHT_PATH`). A fixture default of light would read closer to most real runs, at the cost of touching every train test at once. → seed: Default test_train fixtures to the light review depth
- UNDONE: The build question and preview say "less any of behaviour its builder's first report skips" now that the light depth offers one skippable reviewer at either tier (a Tier 1 read so before 651). The builder's prompt is worded for one or several (`skip_part()`); the question's clause, which the build skill quotes, could be too. → seed: Word the build question's skippable-reviewer clause for one or several
