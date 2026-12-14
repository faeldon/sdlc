
- **Resolved: which matcher applies (Q1).** The code can't answer this. The capture in R1 does, and R2/R3 tie the code to it. A later `claude` is caught only when a person reruns the capture (Verification): no unattended check can see it for free.
- **Resolved: can an allow rule be kept under wrapper matching (Q2).** Yes, under `bypassPermissions`, where an allow rule changes no answer. Under `auto`, only the bare `Bash` (R6). Deny and ask rules always fall back there.
- **Resolved: unreadable files (Q3).** Yes, they fall back whatever the finding (R5–R7), as `bash_rules()` already names them (374 R12). A file whose rules can't be known might hold a deny rule.
- **Left for you: deny and ask under `"command"`.** The intent says no rule falls back when rules match the model's command, and R5 follows it. The cost: if a later `claude` switched to wrapper matching, a host's `deny` rules would stop binding until the capture is rerun.
  - The alternative keeps `deny`/`ask` falling back whatever the finding and lifts only `allow`.
  - Every host `/sdlc:setup` configures, and this repo, has only allow rules, so they still gain.
  - A host that wrote its own deny rules keeps whole-session holds.
- **Left for you: the escalation if the builder can't run the capture.** The design has the build escalate rather than land with `RULES_MATCH = None`. The other choice is to land the plumbing with `None` (behaviour unchanged, docs saying "not established") and run the capture later as its own step.
- **Nits:** none were offered on these paths, so the Requirements section has no `Nits taken in:` line.
