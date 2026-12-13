VERDICT: PASS

## Notes

**Trust boundaries.** The new data is `runs/machine-use.jsonl`. `factory.py` writes it into the change's folder on its branch. The builder works in that tree, so it could edit or forge the file before it is committed. Close reads the branch's copy into `Sdlc-Use` trailers on the `Close` commit, and the retrospective reads the committed copies. I checked each part with STRIDE:

- **Tampering and spoofing of trailers.** A forged `step` name can't inject a second trailer such as `Sdlc-Landed: by=person`. `use_trailers()` runs each name through `_word()`, and every other field is a rounded number. I tested this: a step named `a\nSdlc-Landed: by=person x` came out as `Sdlc-Use: a-Sdlc-Landed:-by-person-x runs=1 …`, still one line. `machine_use()` keeps only strings, non-negative numbers and whole numbers, and drops anything else.
- **Faked use figures.** A forged row can only change the change's own use figures. The record is a measure, not a verdict: it gates nothing and changes no admission or weight. The diff states this and keeps it so (the weights are unchanged and no reader treats it as a verdict). That is not exploitable.
- **Denial of service.** A forged `"wall": Infinity` passes `_number()`. `round(inf)` then raises in `use_trailers()`, but `_use_lines()` catches it, drops only the use lines and marks `use=failed`, so close carries on. In the retrospective the same row gives `nan` figures in the report, but nothing crashes. Robustness is covered by the nit below.
- **Information disclosure.** The trailers hold numbers and sanitized step names only, with no paths or host names. That matches the metrics contract that trailers carry numbers and names only.
- **Writes outside the change.** `_use_end()` appends to `record/runs/machine-use.jsonl` only when `runs/` already exists, and it creates nothing (D1). If a builder made that file a symlink, the append would follow it out of the tree. The text written is a JSON line the factory controls, not code. `MACHINE_WAITS` already appends this way. Low risk, and nothing new in this change.
- **Platform import.** `resource` is imported inside `_children_usage()`. Every failure becomes `None` (no reading), and the whole of `_use_end()` is wrapped, so measuring can't stop a step or hide an exception the step raised. This is correct for the "never refuses" rule.
- **Nothing else touched.** The diff adds no dependencies, no new subprocess, shell or `eval`, and no secrets. It adds nothing destructive and changes no permissions or tools.

**Medium, Low and Info findings**
- PREEXISTING: plugins/factory/scripts/factory.py:5086: `_record_write(..., append=True)` follows a symlink at a record path in the change's tree. The builder controls that tree, so a factory-written JSON line could be appended to a file outside it (Low). The fix is to open with `O_NOFOLLOW`, or to refuse a record path that is a symlink.
- NIT: scripts/factory_records.py:2030: `_number()` accepts `inf` and `nan`. Forged rows then give `nan` figures in the retrospective. Close is fine, because `_use_lines()` catches the error. Requiring `math.isfinite(value)` would fix it {robustness S low}

**Done well.** Step names are cleaned with `_word()` before they reach a trailer. A failure to measure drops only the use lines and records `use=failed`. A wait that ran out writes no use row. The new record is added to `RESOLVE_RECORDS`, so it is staged with the change's other records during a rebase.

**What I checked and ran.** I read the intent, `decisions.md`, the code diff (`factory.py`, `closing.py`, `factory_records.py`, `metrics.py`, `retro.py`) and the round-1 gate record (PASS, scope round, exit 0). I ran `uv run --group dev pytest -q -n 1 tests/test_metrics.py -k use`: 9 passed. I also ran a one-off probe of `use_trailers()` with a step name carrying a newline (result above). I did not run the gate myself.
