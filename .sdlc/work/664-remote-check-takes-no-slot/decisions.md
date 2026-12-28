# Decisions

- [x] D1 (behaviour round 1, finding): `machine_pool.py`'s module docstring (line 4) now lists "a remote check, 664" among the things that hold a share of the pool. That is the opposite of the change, because a remote check now runs unheld. Reword it as an exception. Nothing fails because of it. → decided: seen at landing
