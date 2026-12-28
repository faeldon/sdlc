VERDICT: PASS

## Notes

No Critical or High findings, and no Medium ones. The gate (`build/round-1.gate.md`) passed: `./check.sh --round --remote`, round scope, exit 0.

**Trust boundaries and what each change can reach (STRIDE)**

- **The builder's own report (`own_report()`, `cmd_agent()`).** The file the builder writes is untrusted input that now gets filed and committed.
  - Spoofing a verdict: only `EDITS_ROLES` are read this way. Those roles already have Write on the target, and a reviewer's file is never read. So no role that judges can forge a reply through a file.
  - Tampering and information disclosure: a kept write goes through `_own_folder()`, `_placeholders()` and `_host_redacted()` before it is filed (factory.py around 12653). That is better than today, where a builder's own write sat on disk unredacted.
  - Symlinks: a builder could swap the target for a symlink, and `read_bytes()` would follow it. That gives it nothing new. It could already paste such a file into its reply, the text still has to hold `## Evidence`, and `target.write_text` already followed links before this change.
  - Appended tasks: `before` is set to `start`, the bytes before the session, so the closing message is never added and nothing is filed twice.
  - Undecodable bytes are read with `errors="replace"`, so they can't crash the filing.
- **The slot rule (`_outside_file()`, `slot_free()`).** The paths are words from an agent's command, so they are untrusted. Its one caller, `cmd_command_run()` at 11254, uses the result only to run the call outside the machine pool (`_run_unheld()`). The permission rules have already decided the call, so a wrong "slot-free" is at worst a load issue, never an escalation.
  - The swap keeps every word in place (`SET_ASIDE`) and skips options and words starting with `~`. The program word and the flags are judged as before, so `--output` and grep's follow flags are still refused.
  - Paths are followed through links before the `/dev`, `/proc`, `/sys` and regular-file checks, so a link to `/dev/zero` is caught.
  - `landing.read_only_command()` and `_path_refusal()` are untouched (R10), so the acceptance checks' list stays as strict as before.
  - The only new reach is an `os.stat`/`resolve` on a path the agent names, with no read or open. On a stale network mount that call could stall, but that is theoretical and only delays the agent's own command.
- **Nits a done patch round fixed (`patch_fixed_nits()`).** Two inputs feed it:
  - The direction words come from the vouched ask record and only done rounds count (`done_patches()`), so a model's line never marks a nit fixed.
  - `findings.md` is read without a vouch and sits in the worktree, where a builder could edit it. A builder could renumber a section so the person's `F2` matches a different factory-reviewer nit, which would then not be filed. The cost is one low-value nit left unfiled (a high-value or `L` one is still carried to notes), so this is Low. A possible fix, in a later change if the person wants it, is to read `findings.md` as last committed or as `carry` last wrote it, rather than the worktree copy.
- **`shots()` clearing old PNGs.** `unlink(missing_ok=True)` removes a planted link, never the file it points to. A PNG that can't be removed stops that set with a `problem` before any command runs. This closes a stale file standing in for a shot not taken.
- **`landing.py` (a `[review] sensitive` path).** Only the nit reading and the condition for calling `write_findings()` changed. What it commits and pushes is unchanged, and finding numbers keep their order.
- **Secrets and data:** no secret, credential or machine path appears in the diff or its fixtures. The gate record's `Python:` line is already marked `<home>`.
- **Dependencies:** none added. `stat` is from the standard library.

**What's done well:** a kept write is redacted exactly as a reply is, the swap keeps each word's place so a flag's value can't shift, and the new `- BUILT:` check skips fenced lines and allows one mend, then stops.

**What I checked:**
- Read `intent.md`, `spec.md` and `decisions.md` (D1, the placeholder word, is open and has no security impact).
- Read the diff of `factory.py`, `landing.py` and `patch_round.py`, and the filing path in `cmd_agent()` after the reply is chosen.
- Read `slot_free()` and its one caller, `cmd_command_run()`, and the `WATCHED` list.
- Read the gate record. I ran no tests or gate myself.

- NIT: plugins/factory/scripts/factory.py:5393: `patch_fixed_nits()` reads the worktree's unvouched `findings.md`, so a builder that renumbers a section can make the person's `F<n>` mark another reviewer nit fixed; read it as `carry` last wrote it {robustness M low}
