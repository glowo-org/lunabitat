---
title: The gap in code
kind: code
samples: 2
tl_min: 2
tl_factor: 20
---
Now take the curve $e^u$ near $u = 0$. Its value there is 1 and its slope is 1, so its line is $1 + u$. The gap between the curve and the line is

$$
g(u) = e^u - 1 - u
$$

![The curve, its line at 0, and the gap between them.](figure:the_gap)

This gap is used to watch a language model while it is tuned by reward. Training changes how likely each word is. For each word of the model's answers, take $u = \ln\frac{\text{new probability}}{\text{old probability}}$. When nothing has changed, $u$ is 0, and so is the gap. Otherwise the gap is positive. Its average over many words says how far the model has moved from where it was, and some programs stop training on these answers when it gets too large.

One small step of training moves a model very little, so most $u$ are close to 0. There the formula fails:

```python
u = 1e-8
np.exp(u) - 1 - u    # -6.07747099184471e-17
```

A gap below 0 is impossible. float64 keeps only [about 16 digits](concept:float-precision) of a number. $e^u$ is close to 1 here, and the gap begins only after those digits.

Write a function that gets the gap right for every $u$.

## Task

```python
def solve(u: np.ndarray) -> np.ndarray
```

- `u` is a float64 array of shape `(N,)`, with $1 \le N \le 10^6$. Every value is 0, or $10^{-30} \le |u| \le 700$.
- Return a float64 array of shape `(N,)`: the gap $e^u - 1 - u$ for each value, in the same order.
- The largest tests have a million values, so work on whole arrays.

## Judging

Every value must have at least ten correct digits: with $g$ for the true gap, your value may be off by at most $10^{-10} \cdot g$. For $u = 0$ it must be exactly 0.

To watch a model, fewer would do. But a function that many programs call should be right for all of them.

## Example

```python
solve(np.array([1.0, -1.0, 0.1, 0.0]))
# [0.71828183 0.36787944 0.00517092 0.        ]
```

The first is $e - 2$, and the second is $\frac{1}{e}$.

<!-- hints -->
Close to $0$: which parts come after the line?

<!-- hint -->
How far from $0$ can you trust those parts?

<!-- hint -->
And how close to $0$ can you trust the formula?
<!-- /hints -->
