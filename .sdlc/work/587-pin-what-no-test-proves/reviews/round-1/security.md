VERDICT: PASS

## Notes

No security finding at any severity. The only production change is in a sensitive path, `scripts/register_github.py`, and I found nothing in it that an attacker could use.

**Where untrusted data enters.** There are two places:
- **GitHub's listing.** `plan()` reads it fresh through `fresh()` and `view()`, and it decides which writes a rerun sends.
- **Register text from people or models.** It reaches `defused()` in `scripts/trackers/github.py`.

The diff doesn't change how either input is parsed or checked. With STRIDE in mind, the one property that moves is how a rerun repeats a write (repudiation and integrity of the record). A spoofed or tampered listing has no new effect. Before the change, a write left `sending` was skipped only if that same listing showed it landed. Now it is skipped only if the caller's check of that listing already returned. Either way, the listing is the only thing that can stop a resend.

**Removing the `sending` skip changes no behaviour.** I traced each `landed()` that was removed:
- **The nit holder:** it read `view["nits"].get(theme)`, the same check `holder()` makes just before `once()`.
- **The seed holder:** it read `view["seeds"].get(ident)`, also checked just before.
- **`post`:** it read `view["entries"].get(ident)`. On the move path, `_update()` has just popped that key, so the read was always `None`. On the file path, `plan()` splits an entry the register already holds out of `file` (by `plan_text` with `resumed`).
- **Every other caller** passed `lambda: None`, so the branch could never fire.

So the record's `done` is still the guard against sending twice, and the new lagging-listing test pins it. The worst case is the stopped write itself being sent again while GitHub's listing lags: a duplicate issue or comment, not an exposure. The builder already raised that as D2's finding, and it was the same before this change. `_post_once()`, which the builder's notes call unexamined, is not in the diff.

**Test code**
- `_defused_in_time` runs `sys.executable -c` with a fixed script and the repo's own tracker path as an argument. The text goes in as JSON on stdin, with no `shell=True`. It has a timeout, and its `subprocess.run` sets `encoding="utf-8"`, as the Windows rule requires.
- `test_train.py` puts temp paths into shell commands with `shlex.quote` and into TOML with `json.dumps`. No injection is possible, even with an odd `tmp_path`.
- `FAKE_GH_LAG` lives only in the test fake `gh`, and the `gh` fixture clears it from the environment.
- No secrets, no new dependencies, and nothing destructive.

**What I checked and ran.** I read `intent.md`, `decisions.md`, `build/round-1.md`, `build/round-1.gate.md` and the full diff. I read `_Run`, `write()`, `_update()` and `plan()` in `scripts/register_github.py`, and grepped for every `once()` caller and for how the `skipped`/`file` lists are built. I ran no tests. The gate record shows PASS: `./check.sh --round --remote`, `Scope: round`, exit 0. Its output tail doesn't show a test count.

**Done well.** The builder proved each new test fails when the behaviour it pins is broken. The star-run case is bounded by a killable child process, not left to hang the gate.
