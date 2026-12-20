SELECT value, count(value)
FROM things
GROUP BY value
ORDER BY count(value)
LIMIT 3;