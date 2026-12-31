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

## Setup drafts and asks about the passage

R12: Step 2's question and Step 3's draft of the passage are prose in setup's side file, which
only a revert of those lines could lose.

```sh
grep -qzE 'Should[[:space:]]+`<passage\.target>`[[:space:]]+say[[:space:]]+that[[:space:]]+changes[[:space:]]+here[[:space:]]+start[[:space:]]+with[[:space:]]+`/sdlc:intent`\?[[:space:]]+\(yes[[:space:]]+/[[:space:]]+no\)' skills/setup/drafts.md
grep -qzE 'guide_passage[[:space:]]+=[[:space:]]+false' skills/setup/drafts.md
grep -qzE 'asked[[:space:]]+at[[:space:]]+setup' skills/setup/drafts.md
grep -qzE 'drafts[[:space:]]+`passage\.text`[[:space:]]+into[[:space:]]+`passage\.target`' skills/setup/drafts.md
grep -qzE 'only[[:space:]]+imports[[:space:]]+it' skills/setup/drafts.md
grep -qzE 'keeps[[:space:]]+`/sdlc:intent`' skills/setup/drafts.md
```

## The reference names the passage

R13: what the passage is, where it goes, what counts, the readiness item, the key and uninstall's
listing are prose in `docs/REFERENCE.md`, which only a revert could lose.

```sh
grep -qzE 'guide_passage[[:space:]]+=[[:space:]]+true[[:space:]]+#' docs/REFERENCE.md
grep -qzE '\*\*The[[:space:]]+guide[[:space:]]+passage\.\*\*' docs/REFERENCE.md
grep -qzE '##[[:space:]]+Changes[[:space:]]+go[[:space:]]+through[[:space:]]+sdlc' docs/REFERENCE.md
grep -qzE '`passage`[[:space:]]+item' docs/REFERENCE.md
grep -qzE '`docs\.guide_passage[[:space:]]+=[[:space:]]+false`' docs/REFERENCE.md
grep -qzE 'only[[:space:]]+imports' docs/REFERENCE.md
grep -qzE 'the[[:space:]]+passage.s[[:space:]]+lines' docs/REFERENCE.md
```

## This repo has the passage

R14: this repo's own `AGENTS.md` holds the passage as setup renders it for `.sdlc/SDLC.md`, a few
lines only a revert could take out. `readiness` reads the passage as present wherever a guide file
names `/sdlc:intent` (`test_the_passage_names_the_configured_process_doc`), so these lines are what
keeps its `passage` item `ok` here.

```sh
grep -qzE '##[[:space:]]+Changes[[:space:]]+go[[:space:]]+through[[:space:]]+sdlc' AGENTS.md
grep -qzE 'A[[:space:]]+change[[:space:]]+to[[:space:]]+this[[:space:]]+repo.s[[:space:]]+code,[[:space:]]+config[[:space:]]+or[[:space:]]+tooling[[:space:]]+starts[[:space:]]+with[[:space:]]+`/sdlc:intent`,[[:space:]]+which[[:space:]]+sizes[[:space:]]+it[[:space:]]+and' AGENTS.md
grep -qzE 'opens[[:space:]]+it[[:space:]]+as[[:space:]]+a[[:space:]]+change\.[[:space:]]+Only[[:space:]]+a[[:space:]]+Tier[[:space:]]+0[[:space:]]+change' AGENTS.md
grep -qzE '`\.sdlc/SDLC\.md`[[:space:]]+has[[:space:]]+the[[:space:]]+tiers\.[[:space:]]+Asked[[:space:]]+for[[:space:]]+work[[:space:]]+with[[:space:]]+no[[:space:]]+word[[:space:]]+about[[:space:]]+the[[:space:]]+process,[[:space:]]+offer[[:space:]]+`/sdlc:intent`' AGENTS.md
grep -qzE 'first,[[:space:]]+and[[:space:]]+go[[:space:]]+without[[:space:]]+it[[:space:]]+only[[:space:]]+when[[:space:]]+told[[:space:]]+to\.' AGENTS.md
```

## The feature map names the passage

R15: the `guide passage` entry in `docs/FEATURES.md` is a few lines only a revert could take out.

```sh
grep -qzE '\*\*`guide[[:space:]]+passage`\*\*:.*Specified:[[:space:]]+`docs/REFERENCE\.md`\.[[:space:]]+Depends[[:space:]]+on:[[:space:]]+`/sdlc:setup`' docs/FEATURES.md
```
