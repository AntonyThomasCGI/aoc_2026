.mode box

WITH RECURSIVE
content AS (
	SELECT CAST(readfile('input.txt') AS TEXT) AS data
),
start_pos AS (
	SELECT CONCAT('r', data) AS data FROM content
),
instructions AS (
	SELECT
		1 AS instruction_number,
		substr(data, 1, 1) AS instruction,
		substr(data, 2) AS remaining
	FROM start_pos

	UNION ALL

	SELECT
		instruction_number + 1,
		substr(remaining, 1, 1),
		substr(remaining, 2)
	FROM instructions
	WHERE remaining <> ''
),
const AS (
    SELECT
        'roygbv' AS waypoint_order,
        'rvbgyo' AS dist_max
),
waypoints AS (
    SELECT
        1 AS idx,
        SUBSTR(waypoint_order, 1, 1) AS waypoint,
        SUBSTR(waypoint_order, 2) AS remaining
    FROM const

    UNION ALL
    SELECT
        idx + 1,
        SUBSTR(remaining, 1, 1) AS waypoint,
        SUBSTR(remaining, 2) AS remaining
    FROM waypoints
    WHERE remaining <> ''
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
sort_order AS (
    SELECT
        1 AS n,
        SUBSTR(dist_max, 1, 1) AS waypoint,
        SUBSTR(dist_max, 2) AS remaining
    FROM const

    UNION ALL

    SELECT
        n + 1,
        SUBSTR(remaining, 1, 1) AS waypoint,
        SUBSTR(remaining, 2) AS remaining
    FROM sort_order
    WHERE remaining <> ''
),
ordered_instructions AS (
	SELECT
		instruction,
		(SELECT n FROM sort_order WHERE waypoint = instruction) AS sort_idx
	FROM instructions
),
steps AS (
	SELECT
		instruction as src,
		LEAD(instruction) OVER (ORDER BY sort_idx) AS dest
	FROM ordered_instructions
)

SELECT
	SUM((
		SELECT distance
		FROM counts
		WHERE src = steps.src
		AND tgt = steps.dest
	)) AS part_2
FROM steps;
