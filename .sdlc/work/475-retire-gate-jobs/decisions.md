# Decisions

- [x] D1 (builder round 1, default): Should the R5 check take the shim verdict from `sdlc.py`'s own `deprecations()` and `shims_due()` over this checkout's file, instead of searching `release --check`'s output? Going ahead with that unless told otherwise. → settled by the approver: The spec's own Verification section already says `release --check` is run from the main checkout after landing, because it reads the main checkout's registry. An acceptance check must pass from the change's checkout, so calling `deprecations()` and `shims_due()` over this checkout's file is the same verdict. The test reviewer read it and found it sound (`reviews/round-1/test.md`, R5), and the gate is green.
  - OPTION: run `deprecations()` and `shims_due()` over this checkout's file — it passes before landing and fails if the shim comes back; but it doesn't run `release --check` itself
  - OPTION: search `release --check`'s output as the spec says — it's the literal command, but it reads the main checkout's registry, so it fails at every landing until after the commit
  - WHY: an acceptance check has to pass from the change's checkout before the commit
  - REASON: spec
