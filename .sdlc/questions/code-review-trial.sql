-- How the /code-review trial is going: each change in the window with a /code-review session, its sessions and the dollars they cost, beside the code reviewer's dollars on the same change
SELECT
  change,
  SUM(role = 'code-review') AS trial_sessions,
  ROUND(SUM(CASE WHEN role = 'code-review' THEN usd END), 2) AS trial_usd,
  ROUND(SUM(CASE WHEN role = 'code' THEN usd END), 2) AS code_reviewer_usd
FROM session
WHERE change IN (SELECT value FROM json_each(:window))
GROUP BY change
HAVING SUM(role = 'code-review') > 0
ORDER BY change
