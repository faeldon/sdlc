-- Per stage, over the window's changes: how many were measured, how often the stage stopped for the person, and the minutes of their response and of their time away
-- A sum leaves a change's unrecorded figure out, and is null when none is recorded; the stages
-- come in the order the `Close` commits first record them.
SELECT
  stage,
  COUNT(DISTINCT change) AS measured,
  SUM(stops) AS stops,
  SUM(response) AS response_minutes,
  SUM(away) AS away_minutes
FROM stage
WHERE change IN (SELECT value FROM json_each(:window))
GROUP BY stage
ORDER BY MIN(rowid)
