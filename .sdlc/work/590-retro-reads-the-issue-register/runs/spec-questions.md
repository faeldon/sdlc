
Resolved:
- **Where the switch shows.** In the config's history: the first first-parent commit in the window
  where `_config_at()` reads `[register] backend = "issues"`. The code decides where the register
  is from the base branch's config (`base_config()`, `register_backend()`), and 2026-12-24-21 isn't
  built. Any commit it makes later changes nothing here, since only the config decides.
- **How much of GitHub one retrospective reads.**
  - The comments updated since the window's start, in one paginated read (R3).
  - All issues ever, only when a milestone's seed has left the register and a span is on issues
    (R12).
  - The closed `stage: dropped` issues, only where `land` is `"pr"`, over all time, because
    `_rework()` needs every drop.
  - No cache between runs.
- **Does `_close_apart()`'s archive leave the drop readable?** Partly. The reason can be read back:
  it is `#### Dropped` inside the issue's `intent.md` block, rendered by core's
  `_artifact_block()`. The stage the change reached, and its `proposed:` ids, are not on the issue,
  because `_body_of()` drops the frontmatter. So a marker is needed first, and R13 adds it. Drops
  archived before this change read `dropped_at: unknown`.
- **The intent's "issue events".** Replaced by the marks' own times; see Alternatives rejected.
- **Nits.** I took in 2026-12-26-12, which the intent names; it is R20. The prompt offered no other
  nits.
- **`register_file.py`.** The intent lists it under Affected, but this design doesn't touch it.

Left for you:
- **The intent disagrees with itself here.** "A file register makes no network call" doesn't fit
  "drops through a pull request are counted" on a repo with a file register and `land = "pr"`.
  That repo can make such drops, and they are only on GitHub. The spec reads them whenever `land`
  is `"pr"`, whatever the register. So "no network call" holds only for a file register with
  `land` local (R2). The other choice is to read no drops on a file register and keep
  `DROPS_UNMEASURED` there.
- **The team's counts, or who did what.** The spec counts for the whole team and puts no login in
  the JSON or the report (R19), since the report is committed. A count of what others did, apart
  from this clone's own, would need a login to compare against. Say if you want it.
- **Filed by kind on a file register's report.** The spec puts `register` in the JSON for both
  backends, but in the report only when a span is on issues. That keeps a file register's report
  exactly as it is now. Showing it everywhere would change that report.
- **The stage of drops made before R13.** Those read `unknown`. A fallback could read the
  `stage:` label each issue had before `stage: dropped`, from its label events. It costs one read
  per such issue, and is left out of the spec.
- **A seed's issue closed by hand on GitHub, with no mark.** It reads `vanished`: gone, with no
  record. The other choice is to count it as retired with a reason like `closed on GitHub`.
- **A change on a seed's issue, dropped through a pull request.** It leaves no record at all.
  `_archive_seed()` gives the issue back to the seed and posts nothing, because it expects a `Drop`
  commit. Such a drop can't be counted. Fixing it would mean posting a drop record on the seed's
  issue, which is a write and a change of its own.
- **Retrospectives already made on issues** have no `Sdlc-Seeds:` trailer, so their seed
  follow-through reads `missing` (R11).
- **Size.** This is a large change. It could land as three: the drops (R13–R17), the register's
  history (R1–R12, R18, R19), and the nit (R20) on its own.
