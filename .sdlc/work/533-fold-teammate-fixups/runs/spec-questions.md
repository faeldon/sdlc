
**Resolved**

- **Does a fixup that touches the change's own folder get refused?** Yes, as the Outcome says. I
  widened it to everything under `.sdlc/work/`, because the register and other changes' folders must
  never ride on a change's branch either.
- **Is `Co-authored-by:` the right credit?** Yes. GitHub credits an author from that line and not
  from prose in the body. Authors on a short list of agents get no line.
- **Is a fold a lifecycle state of its own?** No. It reads as `stale`, which already means "run
  close to bring it up to date".
- **How can the question name commits that aren't fetched, when `--check` writes nothing?** It
  fetches into a temporary directory and reads them there.

**Left for you**

- **Should the fold run the gate and acceptance checks before pushing?** The spec says no: close
  runs neither today, the pull request's own checks run on the pushed branch, and the question says
  the fixups weren't gated or reviewed here. Saying yes would catch a bad fix before the push, but
  close would run a host command it never has, and acceptance checks would need a second prompt.
  This matters most in a repo with no CI on its pull requests.
- **One existing test has to change.** Your constraint says the existing close tests pass unchanged,
  but half of `test_a_commit_close_didn_t_push_is_never_overwritten` expects the refusal this change
  replaces. Approving the spec approves rewriting that half.
- **GitHub can merge before close folds.** Auto-merge can stay on after a teammate with write access
  pushes, so a fixup can merge unfolded, and close then refuses the shape, as it does today. The
  spec only documents this. Closing the gap would mean turning auto-merge off when fixups are seen,
  which is a change of its own.

**Nits**

- **Taken:** none.
- **Left:** 2026-12-22-19, 2026-12-22-21, 2026-12-22-22, 2026-12-22-23, 2026-12-22-24 and
  2026-12-22-25. The PR hardening draft (`pr-landing-hardening`) already takes all six, and your
  intent has this change land after it. Taking them here too would do the work twice. If that draft
  is dropped, 2026-12-22-24 and 2026-12-22-25 are the ones worth adding here: both are small, and
  both are in the recovery paths next to this code.

**Order**

- `depends_on:` is empty, because the hardening change has no number yet. Add its number once it is
  opened, or let the train stack the two.

No design notes were named in the prompt, so none were read. The register entry mentions a design
discussion in another seed's notes, which I haven't seen.
