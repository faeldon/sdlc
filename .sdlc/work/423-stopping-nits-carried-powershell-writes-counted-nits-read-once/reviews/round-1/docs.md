VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:2183: it defines `shell_edits=` by listing the shapes it counts (a redirect, `tee`, `sed -i`, `perl -i`, `patch`, `git apply`, an inline Python script) and says a shape not named isn't counted. `metrics._shell()` now also counts PowerShell's `Set-Content`, `Out-File`, `Add-Content` and `New-Item` (not with `-ItemType Directory`), plus the aliases `ac` and `ni`, so the doc says these are uncounted when they are counted. Edit lines 2183-2184 to read: `shell_edits=` (shell commands that write a file: a redirect outside `/dev/` or a temp dir, `tee`, `sed -i`, `perl -i`, `patch`, `git apply`, an inline Python script that writes, or PowerShell's `Set-Content`, `Out-File`, `Add-Content` (or `ac`) and `New-Item` (or `ni`) but of a directory), …

## Notes

- Done well: the docstrings of `_shell()`, `_group_closed()`, `beyond_refusals()` and `cmd_open_seed()` were updated with the code, including removing `_shell()`'s old statement that PowerShell's cmdlets are missed. The approver's and arbiter's new rules are stated in their own briefs, where they apply.
- The single `sdlc.py nits` read in `open-seed` is internal, and no doc I read describes it as two calls. `plugins/factory/README.md`'s descriptions of the arbiter, the approver and nit disposition still hold.
- Read: `intent.md`, `decisions.md` (D1 is an open default; no doc depends on it), and the diff of `plugins/` and `scripts/`. I read AGENTS.md in full and grepped README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md, docs/FEATURES.md, docs/PROCESS.md and `plugins/factory/README.md` for the changed behaviour, then read the matching sections. I didn't run the gate or any tests.
