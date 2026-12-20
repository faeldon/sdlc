# Decisions

- [x] D1 (builder round 1, default): Should `start --for build` make `.sdlc/reports/` ignore itself even on a restart or a patch round, where no spec-writer runs? Going ahead with yes, as R7 says, unless told otherwise. → settled by the approver: R7 words the self-ignoring `.gitignore` as written by every `start <NNN> --for build`, and its test checks the file after `start`. The code reviewer's round-1 notes agree. It adds one ignored file and widens no scope.
  - OPTION: always, as R7 says — one ignored file, so notes written at any spec run are covered; the older "start writes nothing" test now allows that one file
  - OPTION: only when a spec-writer will run (a Tier 2 at plan, an upgrade, a released spec hold) — keeps that older pin as it was; more conditions, and a path missed would leave notes unignored
  - WHY: R7 words it for every `--for build` start, and its test checks the `.gitignore` is there after `start`
