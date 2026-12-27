# Notes

- [x] `tune` lists `autopilot.risk_weights.<k>` for `RISK_WEIGHTS`' keys alone, as R2 says, but → seed: 2026-12-27-16
  `autopilot_config()` also takes a weight for every landing signal kind (`RISK_OTHER` by default)
  and for the `pushed` and `stacked` factors (`RISK_FACTORS`). A host setting one of those sees no
  key for it in `tune`. Listing them would need R2 widened.
- [x] `tune` could not be run with `--commit --check` in the builder's session: it refuses in an → dropped: by design, and the stand-in test pins the argument list. The person's step above covers the live run.
  agent's session, by design (R14). The stand-in test pins its argument list; the spec's
  Verification has the person run it from the main checkout.
