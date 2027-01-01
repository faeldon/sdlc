-- Per severity, the bugs the window's changes fixed: how many trace to a closed change, how many of those had that change's review on file, and how many of those reviews left a finding unfixed
-- Each bug is counted once at each step, and each step counts only bugs the one before it
-- counts. A finding left unfixed is one marked minor, wrong, intentional or recorded. No table
-- says which bug a finding concerns, so none is claimed here.
SELECT
  severity,
  COUNT(*) AS fixed,
  SUM(traced) AS traced,
  SUM(traced AND on_file) AS reviewed,
  SUM(traced AND on_file AND left_one) AS left_unfixed
FROM (
  SELECT
    b.severity,
    b.introducer IS NOT NULL AND b.introducer IN (SELECT name FROM change) AS traced,
    EXISTS (
      SELECT 1 FROM review r WHERE r.change = b.introducer AND r.state = 'file'
    ) AS on_file,
    EXISTS (
      SELECT 1 FROM finding f
      WHERE f.change = b.introducer
        AND f.disposition IN ('minor', 'wrong', 'intentional', 'recorded')
    ) AS left_one
  FROM fixed_bug b
  WHERE b.change IN (SELECT value FROM json_each(:window))
)
GROUP BY severity
ORDER BY severity IS NULL, fixed DESC, severity
