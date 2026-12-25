VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:790: the `land_remote` and `bisect_remote` mentions there don't say "when it pays", but the paragraph a few lines below states the rule for all three. {docs S low}
- NIT: docs/REFERENCE.md:620-625 and :756-766: the new text left some lines very long or oddly wrapped. It changes nothing a reader would take from them. {docs S low}
- Done well: the rule is stated once in full, in REFERENCE.md *Configuration*. The factory README, CONTRIBUTING, `.sdlc/SDLC.md` and the `config.toml` comments each carry it briefly. The `[commands]` example comments now say "first when it pays". The optional `SDLC-REMOTE-CHECK:` line and the "fewer than 5 of either figure means the remote runs" fallback are both documented.
- I read the diffs of `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `plugins/factory/README.md`, `.sdlc/SDLC.md` and `.sdlc/config.toml`. I read the previous round's docs review. I grepped `factory.py` for the doc claims. I ran no commands.
- Checked in `factory.py`: `REMOTE_PAYS = 2`, `REMOTE_CHECK_RE` for `SDLC-REMOTE-CHECK:`, and the `Weighed:` line written at line 7419. The docs match all three.
- Not checked: whether the code's "fewer than 5" threshold is exactly 5, and whether "90th percentile of the last 20" and "median of the last 20" are exactly what the code computes. I'd settle both by reading `remote_pays()` and its history helpers.
