---
title: RGB to Grayscale
subject: cv
rating: 800
tags: [color, intensity]
skills: [color-spaces, integer-and-float-dtypes]
gist: BT.601 luma of a uint8 RGB image in exact integer arithmetic.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 0
samples: [0, 7]
---
Most classic algorithms work on a single channel, so the first step of many pipelines is turning a colour image into grey. The standard ITU-R BT.601 **luma** weights the channels by how sensitive the eye is to them: green most, blue least. A plain mean would turn pure red, green and blue into the same grey.

For a pixel with channels $R, G, B$ (integers 0–255), the grey value is

```
Y = (299 * R + 587 * G + 114 * B + 500) // 1000
```

(integer arithmetic: this is $0.299 R + 0.587 G + 0.114 B$ rounded half up).

![The three colours of the Example and a purple. Each bar adds up the weighted channels: its length, out of 255, is the grey $Y$.](figure:weights)

## Task

```python
def solve(image: np.ndarray) -> np.ndarray
```

- `image` has shape `(H, W, 3)`, dtype `uint8`, channels in **RGB** order, $1 \le H, W \le 2048$.
- Return an `(H, W)` `uint8` array.

## Example

```python
image = np.array([[[255, 0, 0], [0, 255, 0], [0, 0, 255]]], np.uint8)
solve(image)  # [[76, 150, 29]]
```

## Note

Before the division, the sum goes up to 255 500: too large for `uint8`, and for 16 bits as well. A numpy array that overflows wraps around without an error, so convert to a type that is wide enough before you multiply.
