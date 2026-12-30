VERDICT: PASS

## Notes

**Trust boundaries looked at.** I used STRIDE on each one:
1. **The remote's answer.** This is `ls-remote`'s stdout and stderr, plus whatever the fetch inside `pull_base()` brings in.
2. **Config values from the host.** `[release] remote` and `git.base` are passed to git as arguments.
3. **What the pull does to the main checkout's base.** It moves it after a yes, so the question is whether that yes still describes what runs.
4. **The `--check` commands in `READ_ONLY`.** They must stay read-only now that they reach the network.

**Medium: after a pull, close can run a deploy or cleanup command the yes never named.** The problem is in `scripts/closing.py:1520` (`_landing_refusals()` called from `_close_refusals()`) together with `_close_preview()`.
- In the R4 case, the base is behind but the branch holds the remote's tip, so `close --check` gives no refusal. `--check` writes no start ref, so `_close_preview()` uses `at = cfg`, the config as it was before the pull. The question then names that `land_deploy` and `close_cleanup` "word for word".
- At the run, `landing_pull()` fast-forwards the base first. Then `_close_preview()` runs `update-ref` to the new tip and reads `at = _config_at(main, start)`, which is the pulled config.
- So a commit someone pushed to the remote's base after `--check` can change the deploy or cleanup command, and the new command runs on a yes given for the old one. On the local path, close has no `--approved` key to catch this; only `_close_pr()` binds its commands that way (`_agreed()`).
- This isn't High. Someone who can push to the base can already run code through ship's gate after its `base` step. But it breaks the AGENTS.md rule that "the cleanup runs only behind the question's yes", and the spec's sentence about the deploy and cleanup config sitting "on the base the merge will actually move from" doesn't mention it.
- **Fix:** in `_landing_refusals()` (the run, with `pull.state == "pulled"`), compare `_deploy_plan()` and `_cleanup_plan()` read at the old base tip with the same plans read at the new one. If either command changed, refuse with "Nothing has landed: the pull changed what close runs; run close --check again". An alternative is to have `--check` preview `at` from `_config_at(main, tip)` when `pull.state` is `behind` and the tip is held here, and to pin it with a test.

**Low, already true before this change: `ls-remote` matches refs by their ending.** `ls-remote <remote> refs/heads/<base>` matches any ref ending in that path, and `landing_pull()` takes the first line of the output. A remote that advertises something like `refs/foo/refs/heads/main` sorts before the real ref, so its sha gets read as the tip. The worst effect is a wrong state: `ahead` or `current`, which lands as close did before this change, or a refusal. The remote's owner controls the base anyway. `_remote_tip()` and `_base_line()` share the pattern.
- PREEXISTING: scripts/closing.py:2421: `_remote_tip()` takes the first line of a tail-matched `ls-remote` rather than the line whose refname is exactly `refs/heads/<branch>`
- NIT: scripts/closing.py:2594: take the line whose second column is exactly `refs/heads/{trunk}` rather than the first line of `ls-remote`'s output {robustness S med}

**Low: the remote's stderr reaches the model.** `why` holds `ls-remote`'s stderr, which over ssh can include `remote:` lines the server writes. The skill shows it to the model and the person. This already happened through `pull_base()` and `_remote_tip()`, and nothing runs it. Info only.

**What I checked and found sound:**
- **Option injection.** `remote` goes through `remote get-url <remote>` first, so a value like `--upload-pack=…` fails that call and `landing_pull()` returns None before `ls-remote` sees it. The base is always prefixed `refs/heads/`. The `tip` is a hex oid that git checked on the wire, so it can't start with `-`.
- **No new subprocess path.** The only network call is `_ask_remote()`, which sets `GIT_TERMINAL_PROMPT=0`, closes stdin and is bounded by `PULL_BASE_TIMEOUT`. There's no `shell=True`, and no git call names `main`.
- **`--check` stays read-only.** The check-only branch returns before `pull_base()` is called. It only runs `ls-remote`, `cat-file -e`, `merge-base` and `rev-list`, so it writes no ref and no object.
- **Never forced.** The only write is `pull_base()`'s `merge --ff-only` under its own lock, behind the checkout refusals that already exist: a clean main checkout, on the base. R14's walk in `test_the_landing_pull_never_forces` pins this.
- **The `git reset --keep <tip>` in the diverged refusal is advice only, never run.** It comes after `git branch <name> <base>`, so it loses nothing.
- **Release stops after a pull (`pulled` → refusal) before `_release_plan()` edits anything.** So commits brought in by the pull never get swept into a release commit nobody saw. `_release_refusals()` still keeps out a dirty checkout.
- **Reruns, drops and closes through a pull request never reach the network.** That's because of the `kind == "shipped" and not landed and not report["refusals"]` guard, and because `_close_pr()` never calls `_close_refusals()`.
- **No secrets, new dependencies or agent permissions changed.** The skills gain display text and one question variant, with no new commands.

**What I read:** `intent.md`, `spec.md`, `decisions.md` (D1–D3 are open defaults, and I raise nothing against them), the round-1 gate record (`Verdict: PASS`, `./check.sh --round --remote`, Scope: round), and the full diff of `scripts/`, `skills/`, `AGENTS.md` and `docs/REFERENCE.md`. I also read the helpers it relies on: `_ask_remote()`, `_held_here()`, `_close_preview()`, `_step_deploy()`, `_step_cleanup()`, `_agreed()` and `_commands_key()`. I ran no tests; my findings come from reading the code.
