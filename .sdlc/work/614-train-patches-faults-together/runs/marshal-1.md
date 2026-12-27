I'm putting 625 first and 614 last. The two changes share only one file, `docs/REFERENCE.md`, so each counts as overlapping the other, and the overlap rule doesn't decide the order. Size and risk do:

- **625** is small (+36 −3), touches no sensitive paths and depends on nothing. Stacked first, it can close on a green gate without waiting on 614's result.
- **614** is large (+1696 −155) and edits three sensitive paths: `train.py`, `landing.py` and `autopilot.py`. Stacked last, any fault in it shows up at the tip, where it holds up only itself.

Neither depends on the other, so either order is allowed. No change has become ready since the train began, so I'm adding none.

RULING: ORDER 625-tunes-are-pointed-to, 614-train-patches-faults-together
WHY: 625 is small with no sensitive paths, and 614 is large and edits train.py, landing.py and autopilot.py; their one shared file (docs/REFERENCE.md) doesn't set an order, and neither depends on the other, so the small safe change goes first and the risky one last
