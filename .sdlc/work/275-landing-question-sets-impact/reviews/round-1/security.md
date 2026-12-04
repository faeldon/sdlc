VERDICT: PASS

## Notes

**Trust boundaries the diff touches**

1. **The person's typed answer reaching the shell (Other text → skill → `train --begin --impact`).** The skill only passes `<NNN>=<part>`, never the person's words. `_persons_impacts()` checks the value before anything is written: it splits once on the first `=`, the part must be one of `factory.IMPACTS`, and the change must be in the picked batch, matched by `names_change()`. A change given two different values is refused, and a refusal returns before `write_train`. Odd input like `--impact '001=minor;rm -rf'` fails the membership test. `-` and `=` inside an argv element can't inject anything, because the CLI passes a list, never a shell string. Nothing exploitable here.
2. **Trailer and frontmatter injection (`Sdlc-Landed` and `intent.md`'s `impact:` line).** `persons` comes from the four fixed values, and `proposed` from `read_impact()`, whose regex `IMPACT_RE` also allows only the four. Neither can carry a newline or a forged trailer such as `by=person` into `Sdlc-Landed`. `_set_impact()` is reused, edits by line, and never goes through YAML.
3. **Who can set an impact (authorization).** It is refused unless `--by person`, so `auto` and `autopilot` can't pass one, and autopilot's own `--by autopilot` guard (`by_refusal`) still runs first. `land_signals()` still reads only `decision.md`, so a proposed `major` keeps `impact: major` as a signal, and `land --by auto` refuses it whatever is stored (R7). R6 loosens only the `no impact to set` refusal. The `decision.md proposes no - IMPACT:` signal stays, so such a batch is never clear and can't approve itself. No self-approving landing can carry a changed impact (spoofing and elevation of privilege are covered).
4. **Repudiation.** The person's impact is recorded as `impact=`/`proposed=` on the commit's trailer, so their call and the approver's stay apart. `decision.md` is never rewritten.

**Medium, Low and Info findings**

- **Info:** `persons_impact()` reads the stored `impact` from the train state and doesn't check it again before `_set_impact()` and the trailer use it. The state is in the git common dir and only the script writes it, so changing it takes a same-user process acting on purpose. That is the same trust level as the rest of the train state, so it's not a finding. Checking it against `IMPACTS` when it is read would be cheap defence in depth.
- **Info:** `persons_impact()` doesn't look at `by`. That is fine, because only a `--by person` train can store a value and the loop runs `land` with the train's own `by`.

**Checked**

- The full diff of `factory.py`, `landing.py`, the land skill, `metrics.py` and the README.
- The rest of `_land_readiness()`, `by_refusal()` and `train_names()`.
- The gate record `build/round-1.gate.md`: PASS, `./check.sh` exit 0, tree unchanged.

**Not checked:** I ran no tests of my own.

**Done well:** the value is checked before anything is written, autopilot and auto are kept out at `--begin`, and the approver's record is kept apart from the person's on the trailer.
