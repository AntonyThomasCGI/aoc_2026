.mode box

-- Given a tree '#' coordinate (x, y)
-- A square will be fulfilled by trees at:
-- (x, y), (x + n, y), (x, y + n), (x + n, y + n)
-- where 1 <= n <= min(width, height)

WITH RECURSIVE
content AS (
	SELECT REPLACE(CAST(readfile('input.txt') AS TEXT), char(10), '') AS plot
),
const AS (
	SELECT
		141 AS width,
		141 AS height
),
n_sizes AS (
	SELECT 1 AS n
	UNION ALL
	SELECT n + 1
	FROM n_sizes
	WHERE n < (SELECT MIN(width, height) FROM const)
),
trees AS (
	SELECT
		1 AS count,
		0 AS x,
		0 AS y,
		substr(plot, 1, 1) AS tree,
		substr(plot, 2) AS remaining
	FROM content

	UNION ALL

	SELECT
		count + 1,
		count % const.width AS x,
		count / const.height AS y,
		substr(remaining, 1, 1),
		substr(remaining, 2)
	FROM trees
	CROSS JOIN const
	WHERE remaining <> ''
),
trees_by_n AS (
	SELECT
		trees.x,
		trees.y,
		n_sizes.n
	FROM trees
	CROSS JOIN n_sizes
	WHERE trees.tree = '#'
)

SELECT
	COUNT()
FROM trees_by_n
WHERE
	'#' = (
		SELECT tree
		FROM trees
		WHERE
			trees.x = trees_by_n.x + trees_by_n.n
			AND trees.y = trees_by_n.y
	)
	AND '#' = (
		SELECT tree
		FROM trees
		WHERE
			trees.x = trees_by_n.x
			AND trees.y = trees_by_n.y + trees_by_n.n
	)
	AND '#' = (
		SELECT tree
		FROM trees
		WHERE
			trees.x = trees_by_n.x + trees_by_n.n
			AND trees.y = trees_by_n.y + trees_by_n.n
	)
