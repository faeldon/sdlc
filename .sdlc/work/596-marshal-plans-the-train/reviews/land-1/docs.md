VERDICT: PASS

The landing conflict was one test constant in `tests/test_train.py`. It touches no doc, so I checked the diff's docs against what the change does and found nothing false.

## Notes
- NIT: plugins/factory/skills/land/resume.md:8-9: the parenthetical "(`review`: … `refusal`: … `patch`: …)" now follows "`marshal`", so it reads as if it explains `marshal`. It lists the causes the loop doesn't take itself. Rewrap it, and put the parenthetical straight after "any other `cause`". {docs S med}
- NIT: plugins/factory/skills/land/resume.md:70-71: the "Every put-back keeps…" sentence is joined to the `cause` `patch` sentence in one long line. Start a new line there. {docs S low}
- NIT: plugins/factory/skills/land/SKILL.md:259-260: the cancel sentence was reworded, though the diff doesn't change that behaviour. {docs S low}

**Done well**
- The marshal is documented in each place a reader would look. In the factory README that is the train paragraph, the model rationale, the agents table and the `runs/` files (`marshal-<k>.md` and `.checked.md`). REFERENCE.md has `marshal` in its ejection causes. The land skill has the `marshal` step, its `cause` and its report line.
- The put-back rule ("keeps the landing's records and the train's patch rounds") is now stated once, in `resume.md`.
- The marshal's opus model has its reason in the README beside the other role models.

**Read:** AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md and the diff stat. I read the diffs of REFERENCE.md, the factory README and the land skill's `SKILL.md` and `resume.md`. I also read `intent.md`, `build/land-1.md` and the earlier docs review. A grep of AGENTS.md, README.md and CONTRIBUTING.md found no mention of the marshal, and none of them says anything the diff makes false. I ran no commands that write, and no gate or tests.
