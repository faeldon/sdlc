
Questions resolved from the code:
- **Where should the memo open?** In each `cmd_*` call (R1), with one decorator: `factory.py`'s own commands carry it, and the loaded modules' commands are wrapped as `factory.py` binds them. On top of that, `_base_factory()`'s file read is cached by the base's commit id (R5), because that content is fixed and helpers call it from outside any command. Caching `_base()` by itself was rejected: whether a ref exists can change within a process.
- **Does `sdlc.py` have the same gap?** No. It has no git memo at all, only per-process caches (`_TRUNKS`, `_COMMON_DIRS`), so this is a separate design and left out of scope. It's your call whether to log it as a seed.
- **How low can the train-of-two bound go, and should R11's "half" bar be restated?** The driver's land, gate (with land), land-verdicts and close steps, and its train reading, already open a memo (326). Most of the 588 comes from the steps being separate processes and from the `sdlc.py` calls they make, which this change doesn't touch. So the bound becomes the measured figure plus 10%, strictly below 588 (R9), and the comment drops "half". No number can be promised before the build measures it.
- **A hazard the code showed:** `load_config()` already opens the memo, a global, on autopilot's worker threads. R7 makes the memo main-thread-only.

Left for you:
- **The outcome for `_base()`.** The intent says `_base()`'s share should be "well under half". Every stale-free design here only reaches `_base()` calls made under a command. If tests mostly call helpers like `_changed_paths` or `hold_causes` directly, `_base()` may land above half. Accept that as the outcome, or ask for a follow-up that opens a memo in those helpers' test fixtures? The second has a downside: those tests would then depend on the memo being open.
- **The profile method.** The suite-wide count isn't reproducible from the repo, and it's yours to run (Verification). Please confirm it should be counted the same way as on 2026-12-15, so the before and after compare.
- **`_review_list()`.** It has the same pattern (`git show <base>:.sdlc/config.toml` on every call). It's left out because the intent names only the top two readers. Say if you want it taken in here as R5's twin.

Nits: none were offered with this change and the intent names none, so the Requirements section has no `Nits taken in:` line.
