VERDICT: PASS

## Notes
- NIT: skills/setup/drafts.md:97: the `turned on in <repo> with your yes` edit left one very long line, where the rest of the file wraps at about 100 columns. {docs S low}
- NIT: docs/REFERENCE.md:708: the line `settings gh reads … allow-auto-merge --repo <owner/name>` runs past the wrap width of its neighbours. {docs S low}

Done well:
- The diff changes each place that describes `allow-auto-merge`, and each new description matches the code.
  - **`CONTRIBUTING.md`:** the tracker interface now shows `allow_auto_merge(repo, timeout)` and the `repo` key in `proposal(None)`'s result.
  - **`REFERENCE.md`:** the pull request defaults paragraph names the repo and the `--repo` argument.
  - **`FEATURES.md`:** the `allow-auto-merge` entry says it runs with or without setup's commit. It also says the command refuses when `gh` reads another repo.
  - **`drafts.md`:** Step 5 now says the write runs when no commit was made, which settles the case the intent raised. Step 6 says what to report when the setting changed but nothing was committed.
- I found no other mention of the command in `README.md`, `AGENTS.md` or `docs/PROCESS.md` that the diff makes false. `PROCESS.md` only lists the command name, and `SKILL.md` line 113 points to `drafts.md`.
- I read the diff, `intent.md`, `drafts.md`, `REFERENCE.md`, `CONTRIBUTING.md`, `FEATURES.md`, `PROCESS.md` and `SKILL.md`. I ran no commands.
- I did not check `SKILL.md`'s 150-line limit. The gate covers it.
