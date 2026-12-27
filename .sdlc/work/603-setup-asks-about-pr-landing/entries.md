# 603-setup-asks-about-pr-landing — entries

## [2026-12-27-3] [idea] land_facts reads further commit pages until the 90-day window ends or two authors are seen

Left undone by 603-setup-asks-about-pr-landing, carried forward when it landed: `land_facts()` reads one page of 100 commits (spec R3). On this repo, read live, one author filled that page well inside the 90 days, so `capped` held and `land_advice()` recommended nothing. A busy repo with one author gets no recommendation. A follow-up could read further pages until the window ends or `LAND_TEAM` people are seen, whichever comes first.
See .sdlc/work/603-setup-asks-about-pr-landing/notes.md in its commit.
Raised 2026-12-27.
