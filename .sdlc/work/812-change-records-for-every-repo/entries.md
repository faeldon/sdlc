# 812-change-records-for-every-repo — entries

## [2027-01-01-15] [nit] pass discover=False in _records_hosts() to skip the plugin list call on each rebuild

Left undone by 812-change-records-for-every-repo, filed as a nit when it landed: `_records_hosts()` reads the host list through `_read_hosts(home)`, which also runs `_discover()` (`claude plugin list`) on every rebuild, though the records read only its rows. Passing `discover=False` there, as the key's read does, would spare each rebuild that call.
See .sdlc/work/812-change-records-for-every-repo/notes.md in its commit.

Theme: perf
Paths: scripts/retro.py
Cost: S
Value: low
Raised by: 812-change-records-for-every-repo
