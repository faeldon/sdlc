# Decisions

- [x] D1 (builder round 1, default): Ship 648 as `impact: patch`? Going ahead with patch, as the intent recommends, unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: patch — a check now fails only where it should already have failed, and REFERENCE.md now says so
  - OPTION: minor — a host's existing checks can start failing, which a minor flags as a visible change
  - WHY: no open change here has a `checks.md`, and closed changes' checks are never run again
  - REASON: policy
