# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The gate-jobs shim is gone

R5: only putting the shim, its readers or their names back could fail it. The scripts may still
index the `machine` dict's fixed `gate_jobs`, so `machine["gate_jobs"]` alone is let through.
`release --check` reads the main checkout's registry, never this tree's, so its shim verdict is
taken here by its own functions, `deprecations()` and `shims_due()`, over this checkout's file for
any version past 1.15.0.

```sh
! grep -q 'gate-jobs' .sdlc/deprecations.toml &&
! grep -rnE '_gate_jobs\(|_gate_jobs_warning|DEFAULTS\["gate_jobs"\]|DEPRECATED_KEYS|GATE_JOBS_DEFAULT|get\(.gate_jobs.' scripts plugins/factory/scripts &&
! grep -rnE '\[.gate_jobs.\]' scripts plugins/factory/scripts | grep -v 'machine\["gate_jobs"\]' &&
uv run --quiet --group dev python -B -c 'import importlib.util as u, pathlib, sys; s = u.spec_from_file_location("sdlc_check", "scripts/sdlc.py"); m = u.module_from_spec(s); s.loader.exec_module(m); here = pathlib.Path("."); reg = m.deprecations(here, m.load_config(here)[0]); overdue, due = m.shims_due(reg["shims"], "1.15.0", "99.0.0"); sys.exit(not reg["exists"] or bool(reg["problems"]) or any(x["name"] == "gate-jobs" for x in overdue + due))'
```

## No doc reads gate_jobs as live

R6: only a doc edit putting back a live or deprecated `gate_jobs` could fail it. Each file's prose
is joined to one line first, so a rewrap can't hide or make a match; a sample's `gate_jobs =` line
is matched per line.

```sh
for f in docs/REFERENCE.md plugins/factory/README.md plugins/factory/MACHINE.md AGENTS.md; do
  ! tr -s '[:space:]' ' ' < "$f" | grep -qE 'gate_jobs[^.;]{0,80}(deprecated|still read|still bounds)|divided by .gate_jobs|first .gate_jobs. slots|default .gate_jobs' || { echo "$f reads gate_jobs as live"; exit 1; }
  ! grep -nE '^ *#? *gate_jobs *=' "$f" || { echo "$f has a gate_jobs line in a sample"; exit 1; }
done
```
