# Decisions

- [x] D1 (builder round 1, default): Let the move's checks allow for the reaches the spec's rewrite can't show? Going ahead with: the `read_hold()`/`_whole()` and `memory_pressure()` source pins compare with the `factory.` reach dropped (the memory one ignoring line breaks too), and R14's check exempts the five named definitions. → settled by the approver: The spec's rewrite can't show the five reaches the pins and R14's check compare as source, a file or a run-time lookup. The code reviewer saw "no assertion was weakened", the check lists each exemption with its reason, and the move's own checks pass. This is a wording call about the check, not about scope, policy or a published interface.
  - OPTION: exempt the five and normalise the two pins — each change is a reach, no assertion weakened; the check lists every exemption with its reason
  - OPTION: widen R14's rewrite to any `<x>.machine_pool` — covers `WAIT_TURN` without naming it; still needs the other four, and loosens the check for every file
  - OPTION: keep `memory_pressure()` and `read_hold()` in `factory.py` — the pins stay as they were; breaks R1 and R4, and the module would call back into the script
  - WHY: R6's pins and R14's rewrite assume a pin compares behaviour; these five compare source, a file or a run-time lookup
  - REASON: spec
