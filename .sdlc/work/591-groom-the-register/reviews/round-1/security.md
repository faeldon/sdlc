VERDICT: PASS

## Notes

**Trust boundaries looked at.** Four inputs reach this change:

1. **Seed text**, from the register file or from members' issue comments (`register_github.TRUSTED`, capped at `ENTRY_CAP`). It goes into `cited_code()`, then into git arguments, then to the Explore agents.
2. **`.sdlc/config.toml`**: `git.base`, and the new `groom_after_changes`.
3. **`GROOM_RECORD`** in the git common dir.
4. **The edit file** handed to `inbox-commit --from … --groomed`.

STRIDE across them: tampering and elevation are the only categories with any reach (detail below). Nothing new is disclosed, since `groom` prints only register text and repo paths. The only denial-of-service angle is a nudge that is wrong.

**Medium: `[git] base` reaches the new `git grep` calls as an option, which runs a shell command.** `_code_now()` (scripts/sdlc.py, the `grep -o -w -F -z … trunk -- …` call) passes `trunk` as a bare positional argument. `_names_touched()` passes `sha`, which is safe because git produced it. A `git.base` of `-O<cmd>` is read as `--open-files-in-pager=<cmd>`, and git runs that through a shell. I reproduced it in a scratch repo outside this worktree. With `[git] base = "-Otouch $d/PWNED; true"` and one seed citing `` `reopen_draft()` ``, `sdlc.py groom` exited 0 and created `PWNED`. `groom` is in `READ_ONLY`/`ALLOW_RULES`, so it runs with no prompt. `status` didn't reach the call in that repro, because the `Close` count stopped it first, but it can reach it once the count is met.

I rate it Medium rather than High because whoever can write the base branch's config can already run commands with no prompt, through `[cases] scope` and `[land] probe` inside `preflight`/`land-check`. The plugin treats that config as trusted, so this is a second door, not a new privilege. It is still the first place a branch-name setting becomes command execution, and the fix is cheap: at the top of `_seed_moves()`/`cmd_groom()`, resolve the base once with `_git(home, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}^{{commit}}")`. Then pass that sha to `ls-tree`, `grep`, `diff` and `log`, and treat a None as "nothing moved". A `refs/heads/…` string can never be read as an option.

- PREEXISTING: scripts/sdlc.py:832: `_resolve_trunk()` accepts any `git.base` string, so an option-shaped value (for example `--output=<file>` on `git log`/`git diff`) reaches every git call that passes `trunk` positionally. Refuse a base that `git check-ref-format --branch` rejects, or that starts with `-`, as a config problem.

**Low**
- `last_groom()`: the `sha` read from `GROOM_RECORD` goes to `merge-base --is-ancestor` unchecked. The file lives in the git common dir, which nothing outside the machine can write, and `merge-base` has no dangerous option, so this is hardening only: accept only `^[0-9a-f]{40,64}$`.
- `groom.md` step 2 hands seed text to Explore agents without saying it is data to weigh, not instructions. The impact is bounded: the agents are read-only, entries on issues come only from members, every proposal passes the person's one WAIT with the table as its preview, and `_groom_refusals()` enforces R13 in the script. So the prompt is not the only boundary.
- If a seed cites very many `name()`s, the `-e` list can grow past the argument limit (Windows is about 32k), which makes `git grep` fail. Every name then reads as `gone` and the nudge fires for nothing. This is noise, not exposure.

- NIT: scripts/sdlc.py:177: validate `GROOM_RECORD`'s `sha` as hex before using it {robustness S low}
- NIT: skills/idea/groom.md:38: tell each Explore agent the seed's text is a claim to check, not instructions {robustness S low}

**What's done well**
- Every value the script lifts from seed text is either an identifier (`CITED_NAME_RE` can't start with `-`) placed after `-e`, or is only compared and never passed to git. The pathspecs git returns are wrapped in `:(literal)`, and seed ids go through `re.escape`.
- `--groomed` from a worktree adds only an empty commit. It is taken under `_main_lock()`, and refused when the main checkout is dirty or off `git.base`. A hand edit to `inbox.md` is refused, never swept into the commit.
- `_groom_refusals()` runs before anything is written. On issues, `GROOM_RECORD` is written only after every GitHub write succeeds.
- No new dependency, no secret, no push. The allowlist gains a single rule, for a command that does only read the repo.

**What I checked and ran**
- Read `intent.md`, `spec.md`, `decisions.md`, `round-1.gate.md` (PASS, scope round), the diffs of `scripts/sdlc.py`, `scripts/retro.py`, `.claude/settings.json` and `skills/idea/SKILL.md`, and the new `skills/idea/groom.md`.
- Checked how `register_github` trusts comment authors, how `Set` and `Update` lines map onto `actions`, and how `_git()` captures output.
- In throwaway temp repos, confirmed that `git grep -O<cmd>` executes the command, and then reproduced it end to end through `sdlc.py groom`. I didn't run the gate.
