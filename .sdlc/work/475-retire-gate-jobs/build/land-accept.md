ACCEPT: PASS

## Attempt 1

Held: The gate-jobs shim is gone: `! grep -q 'gate-jobs' .sdlc/deprecations.toml && ! grep -rnE '_gate_jobs\(|_gate_jobs_warning|DEFAULTS\["gate_jobs"\]|DEPRECATED_KEYS|GATE_JOBS_DEFAULT|get\(.gate_jobs.' scripts plugins/factory/scripts && ! grep -rnE '\[.gate_jobs.\]' scripts plugins/factory/scripts | grep -v 'machine\["gate_jobs"\]' && uv run --quiet --group dev python -B -c 'import importlib.util as u, pathlib, sys; s = u.spec_from_file_location("sdlc_check", "scripts/sdlc.py"); m = u.module_from_spec(s); s.loader.exec_module(m); here = pathlib.Path("."); reg = m.deprecations(here, m.load_config(here)[0]); overdue, due = m.shims_due(reg["shims"], "1.15.0", "99.0.0"); sys.exit(not reg["exists"] or bool(reg["problems"]) or any(x["name"] == "gate-jobs" for x in overdue + due))'` isn't read-only: `!` isn't a read-only program the list names
Build: 63ef8f712140eb44
By: precheck

- held: The gate-jobs shim is gone: `! grep -q 'gate-jobs' .sdlc/deprecations.toml && ! grep -rnE '_gate_jobs\(|_gate_jobs_warning|DEFAULTS\["gate_jobs"\]|DEPRECATED_KEYS|GATE_JOBS_DEFAULT|get\(.gate_jobs.' scripts plugins/factory/scripts && ! grep -rnE '\[.gate_jobs.\]' scripts plugins/factory/scripts | grep -v 'machine\["gate_jobs"\]' && uv run --quiet --group dev python -B -c 'import importlib.util as u, pathlib, sys; s = u.spec_from_file_location("sdlc_check", "scripts/sdlc.py"); m = u.module_from_spec(s); s.loader.exec_module(m); here = pathlib.Path("."); reg = m.deprecations(here, m.load_config(here)[0]); overdue, due = m.shims_due(reg["shims"], "1.15.0", "99.0.0"); sys.exit(not reg["exists"] or bool(reg["problems"]) or any(x["name"] == "gate-jobs" for x in overdue + due))'` isn't read-only: `!` isn't a read-only program the list names

## Attempt 2

Verdict: PASS
Build: 63ef8f712140eb44

- The gate-jobs shim is gone: exit 0, passed
    (no output)
- No doc reads gate_jobs as live: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 97c158615f2e80c6
By: train

- The gate-jobs shim is gone: exit 0, passed
    (no output)
- No doc reads gate_jobs as live: exit 0, passed
    (no output)
