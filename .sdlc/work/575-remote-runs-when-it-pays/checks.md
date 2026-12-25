# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## No new switch

R11: the rule adds no key, threshold or factor; `REMOTE_PAIRS` keeps its three remote keys, and
`sdlc.py`'s `DEFAULTS` (where every `[commands]` key is declared) and `defaults/` are as they were,
which only a deliberate edit could change.

```sh
test "$(sed -n '/^REMOTE_PAIRS = {/,/^}/p' plugins/factory/scripts/factory.py | grep -c '_remote", ')" = 3 && git diff --quiet "$SDLC_BASE" -- scripts/sdlc.py defaults && ! git grep -nqE '(accept_remote|remote_factor|remote_threshold|remote_pays) *=' -- '*.toml' docs plugins/factory/README.md && grep -q '^REMOTE_PAYS = 2$' plugins/factory/scripts/factory.py
```

## The docs say when a remote pays

R12: each doc that said a remote runs first says it runs first only when it pays, and REFERENCE.md
states the host's `SDLC-REMOTE-CHECK:` contract; only a deliberate rewording could drop one.

```sh
test "$(grep -c 'first when it pays; exit 75' docs/REFERENCE.md)" = 3 && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'runs first wherever `round_check` would when it pays' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Each remote runs first only when it pays' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'without it the remote has no overhead figure and always runs first' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'A remote runs first only when it pays (575)' && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'Each remote runs first only when it pays (575)' && tr -s '[:space:]' ' ' < .sdlc/SDLC.md | grep -qF 'Each remote runs first only when it pays (575)' && grep -qF 'tried first when it pays' .sdlc/config.toml && tr -s '[:space:]' ' ' < tests/remote_gate.py | grep -qF 'it prints `SDLC-REMOTE-CHECK: <seconds>` once' && tr -s '[:space:]' ' ' < tests/remote_gate.py | grep -qF 'runs each remote first only when it pays'
```
