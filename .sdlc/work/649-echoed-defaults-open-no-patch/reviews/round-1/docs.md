VERDICT: PASS

I found no CHANGE lines. The diff touches `unbuilt_answers()` and adds `echoes_followed_builder()`. Of the docs I was given, only the factory README and the decide skill describe that reading, and the diff already updated both:
- `plugins/factory/README.md:182` now says a confirmed reviewer default counts as unbuilt "unless it names a builder default the build follows".
- `plugins/factory/skills/decide/SKILL.md:170` says such a default "is built with it, and never `unbuilt`".

I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` against the diff. I did not read `docs/CONTRIBUTING.md` line by line.
- `docs/REFERENCE.md:1885` only names the `unbuilt` signal and still holds.
- `AGENTS.md` doesn't describe this rule.

## Notes
- NIT: `plugins/factory/README.md:1916`: this passage covers an *open* default that "no later builder round says it built". It could say that an open one echoing a followed builder default isn't counted. That depends on whether the escalation check reads `unbuilt_answers()`, and I did not trace it, so it may not apply. {docs S low}
- NIT: `plugins/factory/README.md:1029`: "an answer no builder report says BUILT for" is still true as a rule. A short mention of the echo exception would help, but one is already at line 182. {docs S low}
- Done well: the change fixed both places that describe the rule, with matching wording.
- I read the `intent.md`, the diff, `plugins/factory/README.md` at lines 179–184, 1024–1034 and 1912–1922, the decide skill at line 170, and `docs/REFERENCE.md` at line 1885.
