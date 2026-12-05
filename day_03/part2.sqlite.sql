.mode box

-- Given grid point (x, y), bounding box size b, rotate amount n
-- A square will be fulfilled by trees '#' at:
-- (x + n, y), (x + b, y + n), (x, y + b - n), (x + b - n, y + b)
-- where 1 <= b <= min(width, height)
-- where 0 <= n < b

WITH RECURSIVE
content AS (
	SELECT REPLACE(CAST(readfile('input.txt') AS TEXT), char(10), '') AS raw_input
),
const AS (
	SELECT
		141 AS width,
		141 AS height
),
b_sizes AS (
	SELECT 1 AS b
	UNION ALL
	SELECT b + 1
	FROM b_sizes
	WHERE b < (SELECT MIN(width, height) - 1 FROM const)
),
n_sizes AS (
    SELECT 0 AS n
    UNION ALL
    SELECT n + 1
    FROM n_sizes
	WHERE n < (SELECT MIN(width, height) FROM const)
),
grid AS (
	SELECT
		1 AS count,
		0 AS x,
		0 AS y,
		substr(raw_input, 1, 1) AS tree,
		substr(raw_input, 2) AS remaining
	FROM content

	UNION ALL

	SELECT
		count + 1,
		count % const.width AS x,
		count / const.height AS y,
		substr(remaining, 1, 1),
		substr(remaining, 2)
	FROM grid
	CROSS JOIN const
	WHERE remaining <> ''
),
trees AS (
    SELECT x, y, tree
    FROM grid
    WHERE tree = '#'
),
grid_by_b_n AS (
	SELECT
		grid.x AS x,
		grid.y AS y,
		b_sizes.b AS b,
        n_sizes.n AS n
	FROM grid
	CROSS JOIN b_sizes
    CROSS JOIN n_sizes
    CROSS JOIN const
    -- Avoid bounding boxes out of grid bounds,
    -- and calculate legit values of n
    WHERE
        (grid.x + b_sizes.b) < (const.width)
        AND (grid.y + b_sizes.b) < (const.height)
        AND n_sizes.n < b_sizes.b
)

SELECT
	COUNT() AS "part_2"
FROM grid_by_b_n gg
WHERE (
	'#' = (
		SELECT tree
		FROM trees
		WHERE
			trees.x = gg.x + gg.n
			AND trees.y = gg.y
	)
	AND '#' = (
		SELECT tree
		FROM trees
		WHERE
			trees.x = gg.x + gg.b
			AND trees.y = gg.y + gg.n
	)
	AND '#' = (
		SELECT tree
		FROM trees
		WHERE
			trees.x = gg.x
			AND trees.y = gg.y + gg.b - gg.n
	)
	AND '#' = (
		SELECT tree
		FROM trees
		WHERE
			trees.x = gg.x + gg.b - gg.n
			AND trees.y = gg.y + gg.b
	)
)