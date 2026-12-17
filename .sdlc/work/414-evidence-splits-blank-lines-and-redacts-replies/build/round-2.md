I made both README fixes the reviewers kept. No code changed, and the factory docs and feature-map tests still pass (47 passed).

- KEPT `plugins/factory/README.md:1029`: I replaced the sentence saying a reply can be edited by hand. It now reads: "The reply the record sits beside is filed with each match written the same way, and `defuse` rewrites one filed before the rule."
- KEPT `plugins/factory/README.md:959`: the `[evidence] redact` comment now says each match is written as `<redacted>` in a record's commands, output and whys, "and in the filed reply".

No new decisions to raise. The default from round 1 (redact every filed reply, but check host patterns only in replies with an evidence record) still stands.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_docs.py tests/test_feature_map.py
```
