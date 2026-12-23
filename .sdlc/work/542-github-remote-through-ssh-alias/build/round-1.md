A GitHub remote reached through an SSH alias (`git@github-work:o/r.git`) now counts as GitHub's for both `review-pr` and the tracker. The change is uncommitted. I didn't run the full suite. The aliases were tested against a fake `ssh`, not a real alias in someone's `~/.ssh/config`.

The prompt says Tier 2, but `intent.md` says `tier: 1` and there is no `spec.md`. I built to the intent's Approach and wrote no `plan.md`, since the change touches one script, its tests and one doc.

## What was built
One slice, in `scripts/trackers/github.py`:
- **Shared reading:** `_remotes()` reads `git remote -v` once for both readers. `_ssh_host()` asks `ssh -G <host>` with no shell and a 5 s timeout, at most once per host per tracker instance.
- **Order:** `_remote_of()` and `unavailable()` try the literal `github.com` first and ask ssh only when that finds nothing. The Approach words this as replacing the literal search. I kept it so that nothing accepted today is refused; `notes.md` says so.
- **Option safety:** a host starting with a dash is never passed to ssh.
- **Docs:** `docs/REFERENCE.md`, *Trackers*, now says an alias counts.

## Tests
The new tests are in `tests/test_pull_review.py`. Before the code, the alias cases failed because the alias wasn't recognised. For each behaviour I then broke the code, saw the test go red, and restored it:

| Behaviour | What I broke | What went red |
|---|---|---|
| `_remote_of()` matches an alias | skipped its alias pass | the six alias cases of `test_an_ssh_alias_is_the_host_ssh_says_it_is` |
| `unavailable()` accepts an alias | skipped its alias check | the same test, seven of its cases |
| Another host isn't GitHub's | accepted any name ending in `github.com` | its `spoof-work` case |
| A failing `ssh -G` changes nothing | ignored its exit code | its `broken` case |
| No ssh, a hanging one, or one that won't start | removed the `which` check and each `except` in turn | `test_with_no_ssh_to_ask_a_remote_is_read_as_written`: `absent` on its assertion, `hangs` and `unrunnable` on the uncaught exception they guard against |
| A literal `github.com` remote wins | let an alias match first | `test_a_remote_on_github_never_asks_ssh` |
| One `ssh -G` per host | removed the cache | `test_each_host_is_asked_once_and_only_for_its_configuration` |
| A dash host never reaches ssh | allowed a leading dash | `test_a_host_that_reads_as_an_option_is_never_given_to_ssh`, which I first had to rewrite because it passed with the code broken |

The final run of the six related test files passed, 746 tests, and ruff is clean.

## Left in `notes.md`
- The board builds its issue links with its own `github.com` pattern, so a repo reached through an alias shows no links there. I read this in the code and didn't try it.

- DECISION: [default: spec] Should an alias whose `hostname` is `ssh.github.com` (GitHub's SSH over port 443) count too? Going ahead with `github.com` only unless told otherwise.
  - OPTION: `github.com` only — exactly what the Outcome says; an alias set up for port 443 stays unknown, as today
  - OPTION: count `ssh.github.com` too — covers people behind a firewall that blocks port 22; goes past the Outcome's wording, and needs one more test
  - WHY: the Outcome names `github.com` and says an alias resolving to another host is not GitHub's

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_pull_review.py tests/test_archive.py tests/test_windows.py tests/test_upstream.py tests/test_base_ci.py tests/test_comment_health.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ git grep -n "no remote on github\|remote points at\|remote on github" -- docs README.md skills scripts
```
