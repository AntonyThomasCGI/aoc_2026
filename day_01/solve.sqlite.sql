WITH RECURSIVE
content AS (
	SELECT CAST(readfile('input.txt') AS TEXT) AS data
),
lines AS (
	SELECT 1 AS line_number,
		substr(data, 1, instr(data || char(10), char(10)) - 1) AS line,
		substr(data || char(10), instr(data || char(10), char(10)) + 1) AS remaining
	FROM content

	UNION ALL

	SELECT line_number + 1,
		substr(remaining, 1, instr(remaining, char(10)) - 1),
		substr(remaining, instr(remaining, char(10)) + 1)
	FROM lines
	WHERE remaining <> ''
),
occurrence AS (
	SELECT
		CAST(line AS INTEGER) AS id,
		COUNT(line) AS occurs
	FROM lines
	GROUP BY id
),
most_common AS (
	SELECT id, occurs
	FROM occurrence
	ORDER BY occurs DESC
	LIMIT 3
),
least_common AS (
	SELECT id, occurs
	FROM occurrence
	ORDER BY occurs ASC
	LIMIT 3
)


-- There is no MULTIPLY(...), EXP(SUM(LN(...)) is the "standard workaround" or whatever...
SELECT "part 1" AS title, EXP(SUM(LN(id))) AS result
FROM most_common

UNION ALL

SELECT "part 2" AS title, EXP(SUM(LN(id))) AS result
FROM least_common;
