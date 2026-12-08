# Decisions

- [x] D1 (behaviour round 1, blocking): Should the new rerun sentences in `guide/process.md` and `docs/FEATURES.md` say when the factory landing actually reruns the checks? Both say it reruns them "before its commit and again as stacked", as the intent words it, but the code doesn't always do either. Recommend qualifying both. → decided: qualify both
  - OPTION: qualify both, for example "reruns it through `factory.py accept` before its commit unless it already passed on the build as it stands, and again on a change the train moves" — matches the code and still passes the guide and feature-map checks; a longer sentence that goes beyond the intent's wording
  - OPTION: keep the intent's wording — short, and the same shape as the landing's question; a host reads that a rerun happens before the commit when a passed precheck means none does
  - WHY: the intent's purpose is that readers learn what the code does
