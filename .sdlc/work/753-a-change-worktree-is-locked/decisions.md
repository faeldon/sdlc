# Decisions

- [x] D1 (builder round 1, default): Check the copy's holders for `number` and `labels` as well as `comments`. Going ahead with all three unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: all three, as the tracker's `_holder()` writes them — readers subscript all three, so any damaged copy counts as no copy; a few more lines
  - OPTION: `comments` only, as the Approach says — matches the Approach; a holder with no `number` or `labels` still crashes `view()`
  - WHY: the test showed `{"number": 1}` still crashing on `KeyError: 'labels'` with only `comments` checked, so the Outcome wouldn't hold
  - REASON: spec
- [x] D2 (builder round 1, default): A batch that approves itself (`--by auto`) also uses the recorded hash, to tell whether the change has checks. Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: the recorded hash — one reading for both; the `accept_due()` rule itself is unchanged
  - OPTION: hash the file again for `auto` alone — the old double reading stays on that path
  - WHY: the Approach says the batch "keeps its own rule", and that rule is `accept_due()`; the hash only decides whether there are checks at all
  - REASON: spec
- [x] D3 (builder round 1, finding): `sdlc.py`'s own NUL-separated readers have the same `\r` fault. `_git_paths()` reads with `encoding="utf-8"` in text mode, and so do the `_git(..., "-z")` reads at about lines 4970–4971 and 7850 and the `run(...)` reads around 8273 and 8825–8867. A path holding `\r` comes back with `\n` in it there. Per the Approach, this is out of scope for this change. → decided: seen at landing
