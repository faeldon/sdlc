# 370-gates-share-the-turn — entries

## [2026-12-14-22] [idea] Qualify the factory README's "never starts ahead" claim to the default gate_jobs

Left undone by 370-gates-share-the-turn, carried forward when it landed: docs: [context] plugins/factory/README.md:350-351: the rework's new sentence, "While it waits for cores it keeps a free turn from the steps behind it, so a gate on its fixed weight never starts ahead of it", is true only under the default `gate_jobs = 1`. `take_plan()` holds back one free turn, so with `gate_jobs = 2`, which is deprecated but still read, a fixed-weight gate behind takes the second turn and starts. I ran `factory_records.take_plan()` on 10 slots, with a fit gate of weight 2 waiting on `cpu` ahead of a fixed gate of weight 3: `gate_jobs = 1` gave `None`, and `gate_jobs = 2` gave `[1, 4, 5]`. Edit the end to "so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it".
See .sdlc/work/370-gates-share-the-turn/notes.md in its commit.
Raised 2026-12-14.
