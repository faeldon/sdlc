VERDICT: PASS

## Notes

I found no Critical or High issues, and no Medium ones either. This change moves code without changing what it does, and the security controls it touches still work as before.

**Trust boundaries looked at.** I checked the four places where untrusted input meets this code, against the STRIDE threat categories:
- **The agent's `stream-json` stream** (model output), read by `session_calls()`.
- **The reply's `## Evidence` citations** (model output), read by `cited_commands()`.
- **The evidence record on disk** (`vouched()`), which an agent could try to forge.
- **Credentials inside the commands and output that get recorded**, removed by `SECRET_SHAPES`.

Each one depends only on code that moved. So the real question was whether the move was word for word.

**What I checked:**
- **The move is word for word.** I compared every line removed from `factory.py` with `evidence.py`, ignoring the `factory.` prefix. The only removed lines not found unchanged in the new module are:
  - the caller-side edits (calls now prefixed with `evidence.`);
  - two local variables renamed (`cited`, `said`);
  - `_Names`, which moved higher up the file;
  - one reformatted call, `_placeholders(_own_folder(...), root)`, now split into two statements. It still applies `_own_folder` and then `_placeholders` to the same arguments, so paths are still replaced with placeholders before a refusal is written.

  The new lines in the module are only its docstring, its imports and `factory = None`. `SECRET_NAME`, `SECRET_SHAPES`, `_redacted()` and `redacted_calls()` did not change, so redaction is the same. A scan of this change's own `build/round-1.evidence.md` shows the redactor working on its docstring text (`Authorization:<redacted>`); no real secret appears in the change's files.
- **Vouching is unchanged.** `write_evidence_record()` still calls `factory._vouch()` before it writes, and `evidence_problems()` still asks `factory.vouched()`. Both go through the live `_Names(globals())` view, so a forged record is still refused, and a test's stand-in on `_vouch` still reaches the code.
- **The module can do no more than before.** Its imports are only `json`, `re`, `shlex` and `pathlib`; it has no `subprocess`, `importlib`, `eval` or `exec`. It reaches only four `factory.` names: `vouched`, `_vouch`, `_placeholders` and `_own_folder`. It starts no process.
- **The loader is safe.** `_load_evidence()` loads `Path(__file__).resolve().parent / "evidence.py"`, which is how `landing.py` is loaded, so it adds no new way to load code from somewhere else. The module's name, `factory_evidence`, is not put in `sys.modules`, so nothing else can replace it under that name.
- **The callers are correct.** In `landing.py` and `run_state.py`, every call now reads `factory.evidence.<name>` with the same arguments. `MEND_MARKERS` now holds the module's own objects. A name left without its prefix would have failed ruff's undefined-name check, F821, inside the gate.
- **The gate passed:** `build/round-1.gate.md` says `GATE: PASS`.
- **No new dependencies.** Nothing here deletes, pushes or publishes.

**One thing for you to decide:** the spec's "ask first" list includes adding `plugins/factory/scripts/evidence.py` to `[review] sensitive`. The code it holds (redaction and the vouched-record check) is what stops a builder's evidence from being faked or a secret from being committed. I recommend adding it, but that belongs in a follow-up, so this review raises no blocking decision.

**Done well:** the move keeps the two seams that guard against forged or leaking records (`_vouch` and `_placeholders`) as single implementations in `factory.py`, rather than copying them into the module.
