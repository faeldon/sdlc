# Decisions

- [x] D1 (builder round 1, default): Read a row with a string `sessionId` but no string `status` as listed with status `null`, and call the output unreadable only when it isn't an array or a row has no `sessionId`. Going ahead with this unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: status null — the factory's own sessions are still matched while background sessions run; a status-less row never sets `disagree`
  - OPTION: whole output unreadable — the constraint read literally; `session` is null whenever any background session is running
  - WHY: the real listing mixes both row shapes, and the intent's "never `none`" applies to the id, which is still checked strictly
  - REASON: spec
- [x] D2 (builder round 1, default): Put an unreadable listing's reason in a per-change `why` key beside a null `session`, and add `disagree` to every change, null when the two agree. Going ahead with these unless told otherwise. → settled by the approver: The intent's Outcome words it per change ("`session` is null with a `why`", `disagree` a line on a change). `cmd_sweep()` and `live_sessions()` do exactly that, so no other option is left to choose.
  - OPTION: per-change `why` beside `session` — reads as the intent's "null with a `why`"; repeated on each change
  - OPTION: one top-level `sessions_why` — said once; a reader looks in two places
  - WHY: the intent's Outcome words it per change
  - REASON: spec
- [x] D3 (builder round 1, finding): In the real output (claude 2.1.352), background sessions have a `state` field instead of `status`. Under the intent's rule that any other row shape counts as unreadable, the sweep would read as unreadable whenever one is running. → decided: seen at landing
- [x] D4 (code round 1, finding): The intent said `claude agents --json` rows have `status`, but real background sessions carry `state`. D1 handles this, so the person should confirm or reject that default. → decided: seen at landing
