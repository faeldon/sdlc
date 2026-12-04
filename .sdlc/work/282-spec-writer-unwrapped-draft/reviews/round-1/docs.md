VERDICT: PASS

No doc this diff touches is made false. The change is a wording edit to `plugins/factory/agents/spec-writer.md` plus a test. It adds no command, key, path or default.

I grepped `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` for "fence" and "wrap". The only hit is `plugins/factory/README.md:748`, which is about something else and still holds. The prompt named no stale lines.

## Notes
- Done well: the rule lives in the agent brief and a test pins it. No doc repeats it.
- Docs read: `AGENTS.md`, the factory README (by grep), the change's `intent.md`, and the diff.
- I did not read `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` in full. I only grepped them.
