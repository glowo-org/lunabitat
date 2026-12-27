---
title: The real button
kind: code
samples: 0
tl_min: 2
---
The reply of the button in the app has to fit on a screen: whole numbers from 0 to 255. So it rounds every sum to the nearest whole number, and then it **cuts** it: a number below 0 becomes 0, and a number above 255 becomes 255. In numpy, [`np.clip`](concept:clip) cuts like this.

$$
R[y, x] = \operatorname{cut}\Big(\operatorname{round}\Big(\sum_{i=0}^{2} \sum_{j=0}^{2} K[i, j] \cdot P[y + i - 1,\ x + j - 1]\Big)\Big)
$$

Look at what this does to one white pixel on black. The filter here is a **sharpener**: it has a large weight in the middle and negative ones beside it.

![The picture, the weights, the sums, and the reply of the button. The sums on red were cut.](figure:cut_away)

The reply is the picture that was sent, as if the button did nothing. The negative weights are gone, and nobody can tell how large the weight in the middle is.

So find better pictures. You may now send three for each filter.

## Task

```python
def solve(act) -> np.ndarray
```

- `act(picture)` sends a picture to the button and returns the reply: an array of the same shape, with whole numbers from 0 to 255. You may call it **three times** for each filter.
- `picture` keeps to the same rules as before: a 2D array, at most 32 pixels high and at most 32 wide, with numbers from 0 to 255. Pixels outside it count as 0.
- Every weight is from $-3$ to $3$. The nine weights add up to 1, or, in the edge filters of test 3, to 0.
- Return the weights $K$, an array of shape `(3, 3)`, as before.

## Judging

The judge again puts 200 different filters behind `act`, in four tests of 50:

- test 1: blurs, with no negative weight;
- test 2: sharpeners, with a large weight in the middle and negative ones all around it;
- test 3: edge filters, with weights that add up to 0;
- test 4: filters with positive and negative weights at any place.

A filter is found when each of your nine weights is within 0.02 of the true one. You pass when all 200 are found, and the result shows how many you found in each test.

A fourth call, or a picture that breaks the rules, stops everything with an error. Its last line says what was wrong.

<!-- hints -->
What if all nine sums started at the same level above 0?

<!-- hint -->
How much should one pixel differ from the rest? Think of the cut and of the rounding.

<!-- hint -->
For edge filters, that pixel can differ in two directions.
<!-- /hints -->
