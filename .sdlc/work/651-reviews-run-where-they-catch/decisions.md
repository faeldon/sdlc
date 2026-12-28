# Decisions

- [x] D1 (security round 1, default): Should a patch round that a sensitive path makes due still get a security read? As written, R5 gives a due round only the roles that raised what it builds. R6 and R7 give a train round that fixes a red gate no reviewer at all, even when it edits a `[review] sensitive` path. Those rounds run after the landing's yes, so builder code on a sensitive path can land with only the gate behind it. Assuming yes: add `security`, when it is in the panel, to any due round that touches a sensitive path. → decided: the assumed default, confirmed
  - OPTION: yes, add security on a sensitive path — keeps `[review] sensitive`'s promise for code written after the yes; costs one session on the rare sensitive patch
  - OPTION: no, as the spec has it — cheapest, and the records show 0 kept in 41; a sensitive path's patch is then judged by the gate alone
  - OPTION: the full panel on a sensitive path, the raised roles otherwise — closest to today on the risky case; costs the most there
  - WHY: `[review] sensitive` exists so that risky paths are never judged by the gate alone, and the patch-round records don't measure what sensitive paths would catch
  - REASON: policy
- [x] D2 (builder round 2, finding): The round gate couldn't run off this machine, because the gate mirror's `.github/workflows/gate.yml` differs from this tree's, so `check` ran it locally. The mirror also warned that its Actions budget runs out in about 0.9 days (2026-12-29), before the month resets, and that raising it by $122 would carry it to 2027-01-01. → decided: seen
- [x] D3 (approver round 2, look): `landing.py` and `train.py` round rules R5 to R7 — a sensitive-path patch round with no security read. This is D1's choice, shown as its own look so the person decides it in `/sdlc-factory:decide`. → decided: accepted as built
  - RISK: medium: builder code on a sensitive path could land after the yes with only the gate behind it.
