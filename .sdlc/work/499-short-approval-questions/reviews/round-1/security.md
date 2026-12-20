VERDICT: PASS

I found no Critical or High issue. A yes still approves what the script recorded, and nothing that runs a host command, deletes or publishes is newly hidden from the person without being in the details. A shorter approval question is a security concern only if it hides something risky, so that is what I checked.

- DECISION: [default: policy] Should the short build/seed question warn when `factory.toml`'s `mode` widens what agents may do (`bypassPermissions`, `dontAsk`)? Assuming no, as spec R3 says.
  - OPTION: no, keep R3 as written — the short form stays the same on every run, and only the base branch sets the mode (`_mode()`), so a change can't widen its own agents. The cost: someone who never opens the details never sees that agents run with no permission prompts.
  - OPTION: add a `⚠ ` line only when the mode is `bypassPermissions` or `dontAsk` — a cheap test of a value `start` already has, and R3's fixture uses the default mode so its test still passes. The cost: one more line on every run in such a repo, which works against "the same on every run stays out".
  - WHY: the person sets the mode on the base branch on purpose, and the approved spec names the permission mode as something to leave out. The person should still hear that this is now one answer away.

## Notes

**Trust boundaries looked at.** Text from the base branch, the change's own files and agent-written records feeds `start --for build` and `land-check`, and from there the person's yes. STRIDE, applied to the approval:
- **Spoofing.** A forged line in the question: covered below under injection.
- **Tampering and repudiation.** What a yes approves is unchanged. The `details` text is the old question with its answers cut off, the hold's `run_digest()` and the seed's `SEED_SHOWN` hash the same inputs as before, and both factory skills say the yes approves the details whether or not they were opened.
- **Elevation of privilege.** Could a model-made change slip something risky past a shorter question? Each fact that runs or changes a host command reaches a `⚠ ` line:
  - **Seed:** the `worktree_setup` command is a `⚠ ` line, and the GitHub issue is named in the opening line.
  - **Landing:** `deploy` and `commands` (a change's own `.sdlc/config.toml` setting a close key) are already landing `signals` (`land_signals()`), and `land_short()` turns every signal into a `⚠ ` line.
  - **Build:** "no gate configured" is a `⚠ ` line.

**Medium / Low:**
- **Low: `close_cleanup` and `git.push` appear only in the landing's details.** Both come from the base branch and run behind the same yes. Cleanup deletes and push publishes, but both are the person's own fixed settings, which fits R3's rule. No change needed. The first option of the decision above would be the natural place to add them later if wanted.
- **Info: injection into the line-by-line short form.** A change's close-key values are JSON-encoded, and hidden or control characters are escaped (`_close_value()`, `CLOSE_HIDDEN`), so agent-written config can't add a fake `⚠ ` line or a fake ask line. Slugs are checked, and the probe's text is its last line only. One gap: `short_question()` doesn't flatten newlines itself. The one multi-line source is the `preflight couldn't be read: …` signal (the last 300 characters of preflight's output), which is not attacker-controlled in any meaningful way.
- - NIT: plugins/factory/scripts/landing.py:1661: `short_question()` and `land_short()` pass each `⚠ ` fact through as given, so a signal with a newline in it (`preflight couldn't be read`'s output tail) breaks R2's one-fact-per-line shape. Joining each fact's whitespace (`" ".join(e.split())`) inside `short_question()` would make the shape hold whatever the source {robustness S low}

**Done well:**
- `show the details` never approves. Both skills say it writes and approves nothing and asks the same dialog again without rerunning `start` or `land-check`. It starts with `show`, not `yes`, so `APPROVE_RE` doesn't match it, and the R6 metrics tests pin this.
- `no` is typed or a dismissed dialog, which is the safe default.
- `dialog_answers()` never lets a typed-only hold answer into the dialog.
- `land-check` sets all three keys to None when the batch is empty.

**Checked and ran:**
- Read `intent.md`, the spec's requirements and design, the whole script diff (`factory.py`, `holding.py`, `landing.py`), and the build and land skill diffs and the `AGENTS.md` diff.
- Read `land_question()`, the full `land_signals()` list, `close_keys_set()` / `_close_value()`, and `_mode()` / `MODES`.
- There is no `decisions.md` in the change folder, so nothing here was already settled.
- The gate record (`build/round-1.gate.md`) shows PASS for `./check.sh --round`, exit 0.
- I ran `uv run --group dev pytest -q -n 1 tests/test_short_questions.py tests/test_metrics.py -k "short or details or dialog or question"`: 111 passed.
- No new dependency.
