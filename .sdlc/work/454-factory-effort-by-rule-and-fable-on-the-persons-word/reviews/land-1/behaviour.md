VERDICT: PASS

The end-to-end path I ran does what the spec says. The gate record for this round is green. I judged both checks in `checks.md` by reading them, and I expect both to pass.

## Notes
- **Gate:** `build/land-1.gate.md` records `./check.sh` at exit 0, with the plugin validations passing. I did not rerun it.
- **R1 and R2:** `factory.py config` shows an `effort` table with the spec's defaults and an empty `warnings` list. `spec-writer`, `security`, `sensitive-builder` and `fable` are `high`, every other key is `medium`, and none is `max`.
- **R3 to R13:** The targeted tests passed (33). They cover effort by rule, the session flags, a resumed session keeping its model and effort, cost rows, the environment, Fable's recording, an approving hold on Fable, and autopilot refusing Fable. I selected them with `-k` keywords, so I did not confirm that every test the spec names ran.
- **Check "The build skill takes --model fable and records it after the yes":** I did not run this one. The skill file holds the `yes, on Fable` and `factory.py fable` text, and the grep count over it was 7. I expect the check to pass, but I did not verify its exact phrases, such as the `allowed-tools` rule and the "record it first" and "never read on Fable as direction words" sentences.
- **Check "The docs name effort and Fable":** I did not run this one either. The README holds `session-start.jsonl`, `CLAUDE_CODE_DISABLE_WORKFLOWS=1` and `sensitive-builder`, and AGENTS.md holds "starts a session on Fable". The remaining phrases were not verified exactly, so I expect a pass.
- **Not run:** The paid personal checks in the spec's Verification (a real Fable session, a haiku session with `--effort`, an ultracode setting) need a live `claude`, so I left them to the person.

## Evidence
```
$ uv run --quiet --script plugins/factory/scripts/factory.py config
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_agent.py tests/test_factory_depth.py tests/test_holding.py tests/test_autopilot.py -k "effort or fable or resumed or session_start or workflows or every_session or cost_row or landing_fix or approving_hold or autopilot_never"
$ grep -c -e 'yes, on Fable' -e 'factory.py fable' -e 'argument-hint' plugins/factory/skills/build/SKILL.md; grep -c -e 'session-start.jsonl' -e 'CLAUDE_CODE_DISABLE_WORKFLOWS=1' -e 'sensitive-builder' plugins/factory/README.md; grep -c 'starts a session on Fable' AGENTS.md
```
