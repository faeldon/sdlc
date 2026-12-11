# Decisions

- [x] D1 (builder round 1, default): `ship` skips the ignore check when the folder isn't in a git checkout. Going ahead with that unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: skip outside git — the existing ship tests that run outside git pass unchanged (R13), and with no git there is no commit for a rule to drop a file from. R11's refusal still covers a git checkout that can't answer.
  - OPTION: refuse on every `None`, outside git too — the literal reading of R11, but it breaks those existing ship tests, against R13.
  - WHY: R11's reason is "can't tell whether files would be lost", and outside git none can be.
