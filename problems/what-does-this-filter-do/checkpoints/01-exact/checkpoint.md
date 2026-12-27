---
title: The laboratory version
kind: code
samples: 0
tl_min: 2
---
The people who build the app have a version of the button for their laboratory. What comes back from it, the **reply**, is exactly what the filter computes. Start with this one.

## Nine weights

Lay the grid of weights on the picture, with its middle on one pixel. Multiply each of the nine pixels under it by the weight that lies on it, and add up the nine products. The sum is the pixel of the reply at the place of the middle.

![One pixel of the reply: the nine products add up to 180. The weight at the top left belongs to the neighbour at the top left (orange).](figure:one_sum)

So every weight belongs to one neighbour: the weight at the top left to the neighbour at the top left, the weight on the right to the neighbour on the right, and so on. Then the grid moves on to the next pixel. With $P$ for the picture, $K$ for the weights and $R$ for the reply:

$$
R[y, x] = \sum_{i=0}^{2} \sum_{j=0}^{2} K[i, j] \cdot P[y + i - 1,\ x + j - 1]
$$

Pixels outside the picture count as 0, so the reply has the same size as the picture. Weights can be negative, and so can the numbers of the reply.

## Task

```python
def solve(act) -> np.ndarray
```

- `act(picture)` sends a picture through the hidden filter and returns the reply, an array of the same shape. You may call it **once**.
- `picture` is a 2D array, at most 32 pixels high and at most 32 wide. Its pixels are numbers from 0 to 255, whole or not.
- Return the weights $K$, an array of shape `(3, 3)`. `K[0, 0]` is the weight at the top left, and `K[0, 2]` the one at the top right.

`solve` runs once for every hidden filter, and each run has its own single call.

## Judging

The judge puts 200 different filters behind `act`, one after another, in four tests of 50. A filter is found when each of your nine weights is within 0.02 of the true one. You pass when all 200 are found.

A second call, or a picture that breaks the rules above, stops everything with an error. Its last line says what was wrong.

## Example

Here the weights behind `act` are `[[0, 0, 0], [0, 0, 1], [0, 0, 0]]`:

```python
act(np.array([[10, 20, 30], [40, 50, 60]]))
# [[20. 30.  0.]
#  [50. 60.  0.]]
```

Only the weight on the right is not 0, so every pixel gets the value of its right neighbour.

<!-- hints -->
When would a sum show only one weight?

<!-- hint -->
In which sums does one pixel appear, and with which weight?
<!-- /hints -->
