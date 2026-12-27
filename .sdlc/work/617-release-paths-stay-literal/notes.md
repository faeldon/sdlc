# Notes

- [x] `plugins/factory/scripts/factory.py`'s `_git_call()` decodes git's stderr strictly as `_git()` did. It is on no release path, so the intent's open question leaves it out here. It could take the same fix if one of its callers ever passes a name that isn't UTF-8. → nit: 2026-12-27-4
