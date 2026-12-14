# Decisions

- [x] R1 (person, direction): keep deny and ask rules falling back whatever the finding, and lift only allow rules
- [x] D1 (builder round 1, blocking): Follow the direction R1 (deny and ask rules fall back whatever the finding; only allow rules are lifted) over spec R5 (any Bash rule keeps holds on under the `command` finding)? Recommend following R1 over R5. → decided: follow R1 over R5
  - OPTION: follow R1 over R5 — `deny` and `ask` keep binding even if a later `claude` changes how it matches; a host with a `deny` or `ask` Bash rule keeps the whole-session hold
  - OPTION: keep R5 — such hosts also get per-command holds; a later matcher change could unbind their `deny` rules until someone reruns the capture
  - WHY: it is the safer of the two for a host's `deny` rules, and only a few hosts lose per-command holds, since `/sdlc:setup` writes only `allow` rules
