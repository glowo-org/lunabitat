---
title: One layer, forward and backward
kind: code
samples: [0, 1, 23]
---
Here you write batch normalisation forward and backward, as it runs **during training**. The way back is the harder half: the mean and the variance come from the whole batch, so every input of a channel has a say in every output of that channel.

## Forward

The input `x` has shape `(N, C, H, W)`: a batch of `N` feature maps with `C` channels. Channel $c$ has $m = N \cdot H \cdot W$ numbers $x_{ncij}$, and the layer computes their mean and their variance,

$$\mu_c = \frac{1}{m} \sum_{n,i,j} x_{ncij} \qquad \sigma_c^2 = \frac{1}{m} \sum_{n,i,j} (x_{ncij} - \mu_c)^2$$

normalises with them, and then scales and shifts with its two parameters per channel, $\gamma_c$ and $\beta_c$:

$$\hat{x}_{ncij} = \frac{x_{ncij} - \mu_c}{\sqrt{\sigma_c^2 + \varepsilon}} \qquad y_{ncij} = \gamma_c \, \hat{x}_{ncij} + \beta_c$$

Three conventions:

- the statistics run over the batch **and** both image axes: one mean and one variance per channel, not one per pixel position and not one per picture;
- the variance divides by $m$, not by $m - 1$;
- the small constant $\varepsilon$ is added to the variance, under the root.

## Backward

The rest of the network turns `y` into one number, the loss $L$. Backpropagation brings `dy`, with $dy_{ncij} = \partial L / \partial y_{ncij}$, and the layer owes three gradients:

- `dgamma` $= \partial L / \partial \gamma$ and `dbeta` $= \partial L / \partial \beta$, each of shape `(C,)`;
- `dx` $= \partial L / \partial x$, of the shape of `x`.

The first two are an ordinary scale and shift. The third is not: an $x$ moves its own $y$ directly, and every $y$ of its channel through the mean and through the variance. The [chain rule](concept:multivariable-chain-rule) has to follow all three roads.

## Task

```python
def solve(x: np.ndarray, gamma: np.ndarray, beta: np.ndarray, eps: float, dy: np.ndarray) -> np.ndarray
```

- `x` and `dy` are float64 arrays of shape `(N, C, H, W)`, with `1 ≤ N ≤ 128`, `1 ≤ C ≤ 512`, `1 ≤ H, W ≤ 64` and at most 524 288 numbers in all.
- `gamma` and `beta` are float64 arrays of shape `(C,)`. A `gamma` may be zero or negative.
- `0 ≤ eps ≤ 0.1`. A channel may be constant, or hold a single number (`N = H = W = 1`); `eps` is positive whenever a variance is 0.
- Return one flat array of `2·N·C·H·W + 2·C` numbers: `y`, then `dx`, then `dgamma`, then `dbeta`, each flattened in row-major order, that is `np.concatenate([y.ravel(), dx.ravel(), dgamma, dbeta])`.

Only numpy is available.

## Judging

Every number must be within `1e-6 · max(1, |expected|)` of the reference. A wrong answer names the first wrong entry of each of the four parts and says which of them are right.

## Example

One channel, two 2×2 maps, and `eps = 0` so that the numbers stay whole:

```python
x = np.array([2.0, 4, 4, 4, 5, 5, 7, 9]).reshape(2, 1, 2, 2)
gamma, beta, eps = np.array([2.0]), np.array([1.0]), 0.0
dy = np.zeros((2, 1, 2, 2)); dy[1, 0, 1, 1] = 8.0      # the loss looks at one output only
solve(x, gamma, beta, eps, dy)
# y      = [-2, 0, 0, 0, 1, 1, 3, 5]
# dx     = [ 2, 0, 0, 0, -1, -1, -3, 3]
# dgamma = [16]        dbeta = [8]
```

The eight numbers have mean 5 and variance 4, so $\hat{x}$ is `[-1.5, -0.5, -0.5, -0.5, 0, 0, 1, 2]` and `y = 2·x̂ + 1`. (PyTorch's own layer refuses `eps = 0` while training; to compare with it, use a tiny `eps` such as `1e-12`.)

Only the last output is in the loss, and yet four other inputs get a gradient. Raise the 2 in the corner: the mean rises and the spread shrinks, and that moves the last output. A layer with a fixed scale and shift would answer `dx = [0, 0, 0, 0, 0, 0, 0, 8]`.

## Note

- **Follow the graph.** Write the forward pass as small steps (the mean, the centred values, the variance, the root, the division, the scale and shift) and walk it backwards one step at a time, as in *A Hidden Layer by Hand*. The centred values are used twice, and so is `x`.
- **Two checks that need no answer.** Add the same number to every $x$ of a channel, and its $y$ does not change: the entries of `dx` in a channel must **sum to 0**. Multiply the centred values by a factor and, with `eps = 0`, nothing changes either: the sum of `dx · x̂` over a channel must be 0 too.
- **A numerical check**, by [finite differences](concept:finite-difference-check). Take $L = \sum y \cdot dy$ for your fixed `dy`. Nudge one entry of `x` up and down by a small $h$, and compare $(L_+ - L_-) / 2h$ with your entry of `dx`.
- `gamma` has shape `(C,)`, and numpy lines a 1D array up with the **last** axis of `x`.
- In the third sample the batch is one small photograph at four exposures, and the loss looks at the first of them only: see where the gradient lands.
