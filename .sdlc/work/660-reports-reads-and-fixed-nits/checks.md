# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
> limit and leaves the working tree as it found it, so any command failing outside an `if` or
> `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The patch answers part asks for BUILT lines

R7: the sentence asking for a `- BUILT:` line moved from `prompts/patch.md`'s `main` part into its
`answers` part, so a train round sent answers is asked too; only moving it back could fail this.

```sh
grep -qzE '##[[:space:]]answers[[:space:]]+The[[:space:]]+person[[:space:]]+answered[^#]*-[[:space:]]+BUILT:[[:space:]]+D<n>:[[:space:]]+<what[[:space:]]+you[[:space:]]+built>' plugins/factory/prompts/patch.md
grep -czE '##[[:space:]]main[[:space:]]+[^#]*-[[:space:]]+BUILT:' plugins/factory/prompts/patch.md | grep -qx 0
```

## The docs say a read outside the checkout is slot-free

R11: the factory README's *Per-command slots*, `MACHINE.md` and `REFERENCE.md` say a regular file
outside the checkout is read slot-free and `/dev`, a FIFO or a directory is not; only rewording
them back could fail this.

```sh
grep -qzE 'outside[[:space:]]+the[[:space:]]+folder[[:space:]]+it[[:space:]]+runs[[:space:]]+in[[:space:]]+but[[:space:]]+a[[:space:]]+regular[[:space:]]+file' plugins/factory/README.md
grep -qzE '`/proc`[[:space:]]+or[[:space:]]+`/sys`,[[:space:]]+a[[:space:]]+FIFO,[[:space:]]+a[[:space:]]+socket,[[:space:]]+a[[:space:]]+directory' plugins/factory/README.md
grep -qzE 'or[[:space:]]+a[[:space:]]+regular[[:space:]]+file[[:space:]]+outside[[:space:]]+it,[[:space:]]+with' plugins/factory/MACHINE.md
grep -qzE 'naming[[:space:]]+`/dev`,[[:space:]]+a[[:space:]]+FIFO[[:space:]]+or[[:space:]]+a[[:space:]]+directory' plugins/factory/MACHINE.md
grep -qzE 'a[[:space:]]+regular[[:space:]]+file[[:space:]]+outside[[:space:]]+it,[[:space:]]+takes[[:space:]]+no[[:space:]]+slot' docs/REFERENCE.md
grep -qzE 'anything[[:space:]]+under[[:space:]]+`/dev`,[[:space:]]+a[[:space:]]+FIFO[[:space:]]+or[[:space:]]+a[[:space:]]+directory' docs/REFERENCE.md
```
