# Notes

- [x] A shell reached by a path the scanner doesn't follow still gets past the guard, as the → dropped: this is the documented "helpful model, not an adversarial one" bar in the spec's Contracts touched. It needs action only if a transcript shows one.
  docstring says: `xargs sh -c`, `find -exec sh -c`, a `python -c "os.system(…)"`, a shell named
  outside `SHELLS`. Each was let through by today's text match only when its text named the step;
  worth a look if one shows up in a transcript.
- [x] `bash <<'EOF'` whose body holds an unmatched apostrophe (`don't`) can't be scanned as → seed: 2026-12-15-20
  commands, so the whole call falls back to `RUN_RE`: a plain-form run in a command position is
  still refused, while a run `RUN_RE` doesn't cover (behind `sudo`, say) passes. Following a quoted body line by line, as bash's own reading of the script does, would
  close that.

- [x] pre-existing: [context] docs/REFERENCE.md:~574: the refusal text tells the model to ask the person to start the owning skill. That is correct for a real run, but it is the wrong advice for a mention. The new matching makes this case rarer, so it is not this change's to fix. → nit: 2026-12-15-21
