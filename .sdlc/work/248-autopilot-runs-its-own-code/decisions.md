# Decisions

- [x] D1 (builder round 1, default): Leave `__pycache__/` and `*.pyc` out of the code fingerprints (contrary to R4's "every file")? Going ahead with leaving them out. → settled by the approver: Skipping `__pycache__/` and `*.pyc` is explained in `plan.md` as a departure from R4's "every file". The round-1 security review judged it sound, because bytecode only caches already-hashed sources, is gitignored, and hashing it would end every run at its first step. Round 2 raised nothing new. It is an implementation detail inside the spec's own aim (R4–R5), not a scope, policy or interface call.
  - OPTION: skip them — they are bytecode of sources already hashed, and gitignored; a run isn't ended by Python's own cache writes
  - OPTION: hash every file — matches R4 word for word; any step that loads a module rewrites `.pyc` and ends the run
  - WHY: hashing them would end every run at its first step
