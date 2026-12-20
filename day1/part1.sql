SELECT value, count(value)
FROM things
GROUP BY value
ORDER BY count(value) DESC
LIMIT 3;