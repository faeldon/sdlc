VERDICT: PASS

No doc now says something false after this diff. I found no stale lines, and no other doc in scope says a missing `serves:` line is a problem or owed.

## Notes
- NIT: docs/REFERENCE.md:~1368: the edited paragraph has a line well over the wrapped width, `before the doc landed is checked against it only once the change rebases onto it. /sdlc:intent proposes…`. Re-wrap it. {docs S low}
- Done well: the `serves:` change is told in one place, REFERENCE.md. The setup skill's stale "name each open change `check` reported for a missing serves line" step and the `drafts.md` "every open change needs a serves line" line were both fixed. The tracker's refusal text now names a key that exists.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I also read the full diff, `intent.md`, and a grep of docs, skills, guide, defaults and templates for the old wording and for `ids = "local"`.
- I didn't read `spec.md` or `plan.md`. The review rested on `intent.md` and the diff.
- I didn't check whether the `COMMAND_RE` change in `metrics.py` needs a doc line. Nothing in the docs I read describes that regex.
