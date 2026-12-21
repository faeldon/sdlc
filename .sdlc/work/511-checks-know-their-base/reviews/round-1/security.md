VERDICT: PASS

## Notes

**Trust boundaries I looked at**
- **The `--base` value going into `sdlc.py accept`.** It reaches git only as a list of arguments, never through a shell. It is resolved with `rev-parse --verify -q <value>^{commit}`, and the `^{commit}` suffix stops a value starting with a dash from being read as an option. I tried `--show-toplevel^{commit}` and `--all^{commit}`: both exit 1, so the value is refused. The ancestry check runs on the resolved sha, not on the raw value. Neither a person nor the train can use the flag to do anything `accept` doesn't already do: it already runs whatever shell `checks.md` holds, behind a prompt, and is never pre-approved.
- **The train's `on`, which goes to `--base`.** The factory writes it into `TRAIN_STATE` in the git common dir. It is read through `train.train_names()` and passed as one argument through `_sdlc()`. It is never trusted blindly, because `sdlc.py` checks again that it is an ancestor of `HEAD`. Passing no `--base` while `stacking` is under way avoids handing over a value that is half-way through changing.
- **The checks' environment.** It starts from `os.environ` with `SDLC_BASE` removed, then sets the script's own value if it found one, and passes the result through `host_env(env)`. So an inherited value can never override the script's (R1, R2), and `host_env`'s removal of the plugin's virtual environment works as before. There is no `shell=True`, and encoding and errors are unchanged.
- **The default trunk.** It comes from `load_config(main_root(root))`, which reads the main checkout's config, so a change can't steer its own default base. A host's config is trusted input.
- **Warnings shown at the landing and in the approve prompt.** Each warning is `checks.md: ## <name>: ` followed by fixed text, where the name is a one-line heading. It can't add a line to the landing details, and the details already show that name. `prompt_part` fills the template with `Template.substitute` and never reads the filled text for placeholders, so `$$SDLC_BASE` comes out as a literal `$SDLC_BASE` and a name holding `${…}` stays as written.
- **Spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege (the STRIDE categories)**
  - Nothing new crosses a privilege boundary.
  - `accept` stays out of `ALLOW_RULES` and every `allowed-tools`.
  - The read-only list and `precheck`'s holding are unchanged: a check naming `"$SDLC_BASE"` holds a `$`, so it is still held for the person's prompt.
  - The new `checks` signal line only makes a batch approve itself less often, so it adds friction and removes none.
  - No secrets, logs or new dependencies are involved.

**Info**
- The approve prompt now quotes a check heading the builder wrote. That is agent-written text reaching another agent. The approver already reads `checks.md` whole, so this adds no new way to inject text. The approver is also not the only control: the landing's signals and the person's yes still stand. Nothing to fix.

**What I checked**
- I read `intent.md`, `spec.md` and the diffs of `scripts/sdlc.py`, `factory.py`, `landing.py` and `prompts/approve.md`.
- I read `host_env`, `prompt_part` and `train_names` in their files to confirm how they behave.
- I ran `git rev-parse --verify -q "--show-toplevel^{commit}"` and `git rev-parse --verify -q "--all^{commit}"`: both exit 1.
- `build/round-1.gate.md` shows the round's gate, `./check.sh --round`, passed with exit 0 at scope `round`. I did not rerun it.
