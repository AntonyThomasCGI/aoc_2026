.mode box

WITH RECURSIVE
content AS (
	SELECT CAST(readfile('example.txt') AS TEXT) AS data
),
lines AS (
	SELECT
		1 AS line_number,
		substr(data, 1, instr(data || char(10), char(10)) - 1) AS line,
		substr(data || char(10), instr(data || char(10), char(10)) + 1) AS remaining
	FROM content

	UNION ALL

	SELECT
		line_number + 1,
		substr(remaining, 1, instr(remaining, char(10)) - 1),
		substr(remaining, instr(remaining, char(10)) + 1)
	FROM lines
	WHERE remaining <> ''
)
SELECT line_number, line
FROM lines;