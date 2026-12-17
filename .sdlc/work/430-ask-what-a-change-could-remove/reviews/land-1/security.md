VERDICT: PASS

## Notes

No security problems in this change. It is mostly prose: the intent template gets a new "Adds or removes" prompt, the spec template and the spec-writer's brief now ask that a subtraction be weighed, `guide/process.md` gets a new block, and the docs and skill text are updated. The only new code is the retrospective's subtraction question, in `scripts/retro.py` and `scripts/indicators.py`. That is where the trust boundaries are, and I worked through them with STRIDE:

- **Input from the repo's config.** `_rule_paths()` reads the `docs.review`, `docs.policy` and `docs.process` paths and `git.base` from `load_config()`. `_rule_items()` runs `git show <ref>:<path>` on them through `sdlc._git()`, which calls `subprocess.run(["git", "-C", root, *args])`: an argument list, no shell. The argument starts with the ref, so a path can't be read as a git option. A config could point at another file in its own repo, but `git show` only reads objects the repo already holds, so nothing outside it is exposed (no information-disclosure or elevation-of-privilege risk). The ref is the base branch already used elsewhere in retro, so this adds no new exposure there.
- **Repo content in the report.** Rule names from the docs and template block names go into a Markdown table through `indicators.cell()`, which escapes `\` and `|`. Paths go out through `_code()`, which makes its fence longer than any run of backticks in the path. Change names come from history. No HTML, shell or `eval` is involved. Doc text can't break the table or the code spans in a way that does harm (no tampering risk).
- **Model input.** `simplicity.subtraction` is added to the Simplicity pillar's bundle (`INSIGHT_DATA`). Its text is drawn from the repo's own docs and paths, the same trust level the bundle already carries (`prose`, `surface`). The insight agents have no write tools, and the retro skill keeps its WAIT before it writes anything. The prompt is not the only safeguard here.
- **Writes and destructive operations.** None are added. `_subtraction()`, `_rules()`, `repeat_runs()` and `rework_chains()` only read history and compute. Retro stays read-only except for its report.
- **Denial of service.** `rework_chains()` walks declared `reworks:` links and skips any change already on the current path, so a cycle ends. Paths can multiply in a deliberately branching graph, but the graph comes from the repo's own committed records, so this isn't exploitable. `repeat_runs()` is a sliding window.
- **Secrets and dependencies.** No secret appears in the code, tests or the change's own files that I read (intent, decisions, the gate's record). No new dependency: only `datetime.date` from the standard library.
- **Agent prompts.** The intent-writer, spec-writer and build skill changes only add a prose section to what they write. They grant no tool or permission.

The landing gate (`build/land-1.gate.md`) is green: `./check.sh`, exit 0. I didn't run it myself.

**What I checked:** the whole diff `57ff31a2…HEAD` for `scripts/`, `skills/`, `plugins/` and `.sdlc/setup.json`, plus `sdlc._git()`, `indicators.cell()`, `retro._code()`, `intent.md` and `decisions.md`. D1 is answered (the person runs `record`), and the `setup.json` hash change matches it.
