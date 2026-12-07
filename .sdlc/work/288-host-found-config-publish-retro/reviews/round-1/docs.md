VERDICT: PASS

No doc now says something false, and I found no gap a reader would need filled.

- `docs/REFERENCE.md` (publish section, ~line 1196) now says a repo with no `version_files` pushes `main` alone. This fixes the old "listing and nothing else" wording, which only held for release.
- `docs/REFERENCE.md` (retro `hosts` section, ~line 1627) now describes `versions.setup_recorded` and says no host is called behind on it.
- `skills/retro/SKILL.md` and `skills/publish/SKILL.md` say the same.
- The `docs.reviewed` fix needs no doc edit, because REFERENCE already documented it as a list.
- I grepped all four docs for "behind" and for the old behaviour of retro and publish. None of them still claims it.

## Notes
- NIT: skills/publish/SKILL.md:46-49: the new sentence wraps unevenly, with a long line before the `With no` break. `{docs S low}`
- NIT: skills/retro/SKILL.md:70-72: the last line of the hosts bullet runs past the wrap width. `{docs S low}`
- Done well: the REFERENCE edits are short and put the caveat where the figure is described. The publish skill's description also now covers the repo that never versions.
- Read: the diff, `intent.md`, and the AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md passages that mention publish, `version_files` or "behind". I ran only grep and git diff.
