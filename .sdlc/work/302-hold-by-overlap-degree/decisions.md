# Decisions

- [x] D1 (builder round 1, default): TOML, YAML and JSON files get no spans, following the spec's edge case ("has no spans … reads `mentioned only`") over R3's "any other file". Going ahead with no spans unless told otherwise. → settled by the approver: The approved spec's edge case says a file whose kind `symbol_spans()` doesn't know (TOML, YAML) has no spans, reads `mentioned only` and never holds by itself. The build follows it with `DATA_SUFFIXES` in `factory.py`, which treats JSON as the same kind of data file.
  - OPTION: no spans for data files — a named config key never counts as the same code, so the hold for it is typed only; matches the edge case
  - OPTION: R3 as written — top-level keys become spans, so a named key the open change edits holds; contradicts the edge case
  - WHY: the spec's edge-case line names TOML and YAML explicitly, and a key is shared config, which the train's resolver absorbs
- [x] D2 (builder round 1, default): Each overlap entry also carries `unread` (true when git couldn't read the path), beside R1's fields, and several paths' measures are joined by ` | ` in `wait_text()`. Going ahead with both unless told otherwise. → settled by the approver: The spec's edge case requires a path git can't read to show as `unread` and to hold, so the field carries an approved behaviour. R1 and R7 leave the join between paths open, the spec's Design says core reads none of `overlap`, and `wait_text()` joins with ` | `.
  - OPTION: `unread` field, ` | ` join — the "unread holds" edge case shows in the data and the wording; ` | ` can't clash with `; sensitive` or the answers' ` / `
  - OPTION: no field, `; ` join — exactly R1's list; an unread path looks like an empty measure, and `; ` runs into `; sensitive`
  - WHY: the spec's edge case needs an unread path to hold and be named, and R7 leaves the join between paths open
