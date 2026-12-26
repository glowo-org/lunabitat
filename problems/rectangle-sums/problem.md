---
title: Rectangle Sums
subject: bits-and-bobs
rating: 900
tags: [integral-image, prefix-sums, vectorization]
similar: [box-filter]
skills: [integral-images, fancy-indexing]
assumes: [fancy-indexing]
after_ac: [integral-images]
gist: Answer up to 200 000 rectangle-sum queries on one image.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 1e-6
tables: [rects]
samples: [0, 1]
---
Answer many "what is the sum of this rectangle?" queries on one image. With an **integral image**, each query costs four lookups whatever the rectangle's size.

Each query is $[y_0, x_0, y_1, x_1]$ and asks for the sum of `image[y0:y1, x0:x1]` (half-open, like Python slicing). Empty rectangles ($y_0 = y_1$ or $x_0 = x_1$) sum to 0.

Entry $S[y, x]$ of the table from *Integral Image* is the sum of `image[:y, :x]`, a rectangle that starts at the top-left pixel of the image. A query can start anywhere.

![The query $1, 1, 3, 4$ asks for the green pixels, which sum to 14. One lookup in the table, at $y = 3$, $x = 4$, gives green and blue together: 24.](figure:one_lookup)

Three more lookups leave only the green.

## Task

```python
def solve(image: np.ndarray, rects: np.ndarray) -> np.ndarray
```

- `image` has shape `(H, W)`, values in $[0, 1]$ (small whole numbers in the Example), $1 \le H, W \le 2000$.
- `rects` has shape `(Q, 4)`, integers with $0 \le y_0 \le y_1 \le H$, $0 \le x_0 \le x_1 \le W$, $1 \le Q \le 200\,000$.
- Return a `(Q,)` array of sums.

## Example

```python
image = np.array([[1, 2], [3, 4]], float)
rects = np.array([[0, 0, 2, 2], [1, 0, 2, 2], [0, 1, 1, 2], [1, 1, 1, 2]])
solve(image, rects)  # [10, 7, 2, 0]
```

## Note

The table is a [2D prefix sum](concept:integral-images). Slicing out every rectangle and summing it is far too slow for 200 000 queries. Even with the table, a Python loop over them is slow: [fancy indexing](concept:fancy-indexing) reads the table for all queries at once.
