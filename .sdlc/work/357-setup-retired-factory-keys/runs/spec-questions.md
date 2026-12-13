
Resolved:
- **Only when the factory is enabled, or whenever the file exists?** Whenever the base branch's `factory.toml` exists. `factory_enabled()` reads each person's settings files, and its own docstring calls it a hint ("a wrong answer only hides intent's factory option"). Using it would make `drift` and `complete` differ between teammates for one commit.
- **Deprecated in `report` and retired in `breaking`?** Yes. `drift()`'s docstring defines `breaking` as what the plugin would now misread, and a deprecated key is still read. The running version against `until` decides which, so 1.16.0 switches it with no edit (R2, R3).

Left for you:
- **When does core's `gate_jobs` note itself go?** It has to outlive the `gate-jobs` shim (1.16.0), or a host is back to the setting going unread without a word. It could stay for good, since a key nobody reads costs nothing. It could get its own `.sdlc/deprecations.toml` entry that drops it at the next major, after which a leftover line goes unreported. Or it could be dropped a fixed number of minors later. The spec leaves it with no removal date.
- **A host keeping `gate_jobs` on purpose until 1.16.0.** As designed, its setup is never `complete` while the line stays, the same as an unknown key in `config.toml` today. If you'd rather a deprecated key alone didn't hold `complete` back, `drift_pending()` would need a carve-out, which `status`'s nudge shares. I'd keep it as designed.
