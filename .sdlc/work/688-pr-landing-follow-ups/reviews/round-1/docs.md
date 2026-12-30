VERDICT: PASS

The docs still tell the truth after this diff. I found nothing false and nothing the diff adds that a reader couldn't find.

- **`docs/CONTRIBUTING.md`, *Writing a tracker*:** `proposal()`'s return shape now lists `check_links`. The new text says it is optional, plain `https://`, and falls back to the pull request's checks page. That matches `check_links()` and `safe_link()` in `scripts/trackers/github.py`.
- **`docs/REFERENCE.md`, `pr_checks`:** `pr_check_links` matches `closing.pr_check_links()`. Both the "link GitHub gives (else the checks page)" wording and the new *Guarding the gate* paragraph match the intent.
- **`docs/REFERENCE.md`, direct train:** the agent-session refusal now applies to `--by person` and `--by auto` whatever the `--way`. That matches the new `train.agent_refusal()`, which `_train_begin` calls right after `by_refusal()`.
- **`plugins/factory/README.md`:** the new sentence about `train --begin` in an agent's session matches `agent_refusal()`.
- **`AGENTS.md`:** it names `train.way_refusal()` as the guard against autopilot landing a change directly. That is still true, because `way_refusal()` still refuses any `by` other than `person`.
- **`README.md`:** the diff doesn't touch anything it covers.

## Notes
- NIT: `plugins/factory/README.md`:~47: "So is `train --begin …`" can be read as "refused under autopilot" too. Autopilot's `--by autopilot` is not refused by `agent_refusal()`. Adding "(`--by autopilot` is its own rule)" would remove the doubt. {docs S low}
- Done well: the doc changes are small. Each states a fact once, in the doc that owns it, and the new tracker field is marked optional with its fallback.
- I read `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`, `intent.md`, and the diffs of `train.py`, `closing.py` and `trackers/github.py`. I did not read `README.md` in full, since the diff touches nothing it covers. I ran no commands.
