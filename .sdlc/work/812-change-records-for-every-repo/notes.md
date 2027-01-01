# Notes

- [x] `_records_hosts()` reads the host list through `_read_hosts(home)`, which also runs → nit: 2027-01-01-15
  `_discover()` (`claude plugin list`) on every rebuild, though the records read only its rows.
  Passing `discover=False` there, as the key's read does, would spare each rebuild that call.
