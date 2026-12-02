.mode box

WITH RECURSIVE
content AS (
	SELECT CAST(readfile('example.txt') AS TEXT) AS data
),
start_pos AS (
	-- always start at 'r' waypoint, just prepend it to data
	SELECT CONCAT('r', data) AS data
	FROM content
),
instructions AS (
	SELECT 1 AS instruction_number,
		substr(data, 1, 1) AS instruction,
		substr(data, 2) AS remaining
	FROM start_pos

	UNION ALL

	SELECT instruction_number + 1,
		substr(remaining, 1, 1),
		substr(remaining, 2)
	FROM instructions
	WHERE remaining <> ''
),
waypoints(waypoint, idx) AS (
    VALUES
		('r', 0),
		('o', 1),
		('y', 2),
		('g', 3),
		('b', 4),
		('v', 5)
),
-- eye bleach moment:
one_counts AS (
	SELECT
		idx,
		1 AS distance,
		waypoint AS src,
		COALESCE(
			LEAD(waypoint) OVER (ORDER BY idx),
			FIRST_VALUE(waypoint) OVER (ORDER BY idx)
		) AS tgt
	FROM waypoints
),
two_counts AS (
	SELECT
		idx,
		2 AS distance,
		src,
		COALESCE(
			LEAD(tgt) OVER (ORDER BY idx),
			FIRST_VALUE(tgt) OVER (ORDER BY idx)
		) AS tgt
	FROM one_counts
),
three_counts AS (
	SELECT
		idx,
		3 AS distance,
		src,
		COALESCE(
			LEAD(tgt) OVER (ORDER BY idx),
			FIRST_VALUE(tgt) OVER (ORDER BY idx)
		) AS tgt
	FROM two_counts
),
four_counts AS (
	SELECT
		idx,
		4 AS distance,
		src,
		COALESCE(
			LEAD(tgt) OVER (ORDER BY idx),
			FIRST_VALUE(tgt) OVER (ORDER BY idx)
		) AS tgt
	FROM three_counts
),
five_counts AS (
	SELECT
		idx,
		5 AS distance,
		src,
		COALESCE(
			LEAD(tgt) OVER (ORDER BY idx),
			FIRST_VALUE(tgt) OVER (ORDER BY idx)
		) AS tgt
	FROM four_counts
),
six_counts AS (
	SELECT
		idx,
		6 AS distance,
		src,
		COALESCE(
			LEAD(tgt) OVER (ORDER BY idx),
			FIRST_VALUE(tgt) OVER (ORDER BY idx)
		) AS tgt
	FROM five_counts
),
counts AS (
	SELECT * FROM one_counts
	UNION ALL
	SELECT * FROM two_counts
	UNION ALL
	SELECT * FROM three_counts
	UNION ALL
	SELECT * FROM four_counts
	UNION ALL
	SELECT * FROM five_counts
	UNION ALL
	SELECT * FROM six_counts
),
steps AS (
	SELECT
		instruction as src,
		LEAD(instruction) OVER (ORDER BY instruction_number) AS dest
	FROM instructions
)


SELECT
	SUM((
		SELECT distance
		FROM counts
		WHERE src = steps.src
		AND tgt = steps.dest
	)) AS part_1
FROM steps
