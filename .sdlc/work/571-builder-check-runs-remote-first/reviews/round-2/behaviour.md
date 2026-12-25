VERDICT: PASS

Both changes kept last round are done in `docs/CONTRIBUTING.md`. No CHANGE, DECISION or FINDING.

- **Line 92:** it now says `factory.py check` gets a gate's share only "when it runs `check` here, after `round_remote` exits 75". That is the wording I asked for.
- **Lines 140-141:** the aside about `./check.sh --round --remote` is gone. The sentence reads "`./check.sh` run plainly (CI, the landing's gate, ship, the hand gate and `factory.py check`, which first tries the remote round gate) leaves nothing out". Plain `./check.sh` omits nothing, `factory.py check` sits beside the other gates, and the remote-first clause is short. The lines are reflowed, though one line (around 135) wraps a little short.

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The spec names no end-to-end path beyond the documented behaviour. The change is docs only this round, so I checked the text against the gate record.
- I ran no tests. Only the first command ran, and it exited 75 because the machine's slots stayed short. After that I read the files only.

## Evidence
My first command (listing files and reading the round-2 gate record and both doc passages) exited 75: the machine's slots stayed short for 301.7 s, so it didn't run. I ran it again as read-only commands without the slot wait, and it completed.

`build/round-2.gate.md` shows `GATE: PASS`. The command was `./check.sh --round --remote` with scope round and exit 0. I did not run the gate again.

I read `docs/CONTRIBUTING.md` lines 85–96 and 132–148 and checked each kept change against the quoted wording.
