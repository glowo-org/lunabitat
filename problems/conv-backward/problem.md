---
title: Backward Pass of a Convolution Layer
subject: deep-learning
rating: 1700
tags: [cnn, convolution, gradients, vectorization]
similar: [conv2d-same, max-pool, linear-to-cnn]
skills: [convolution-layer, sliding-window-views]
assumes: [sliding-window-views]
gist: Gradients of a loss with respect to the input, weights and bias of a strided, zero-padded convolution layer, given the gradient of its output.
composer: Fable 5.2
reviewer: Opus 5.6
tl_factor: 15
samples: [0, 1, 25]
---
When PyTorch runs `loss.backward()`, every layer is handed the gradient of the loss with respect to its **output**. It has to answer with two things: the gradient with respect to its **parameters**, which the optimiser uses, and the gradient with respect to its **input**, which goes to the layer before it. For a fully connected layer each of them is one matrix product. In a convolution layer one weight touches many pixels, and one pixel feeds many outputs. So what comes back to a weight or a pixel is a sum over all the products it took part in.

The layer is PyTorch's `Conv2d`: a cross-correlation (the kernel is not flipped) with a stride $s$ and a zero padding $p$. Its input `x` has shape `(N, C_in, H, W)`, its weights `w` have shape `(C_out, C_in, k, k)` and its bias `b` has shape `(C_out,)`. Let `xp` be `x` with $p$ rows of zeros added above and below every image and $p$ columns of zeros added left and right of it. The forward pass is

$$
y[n, o, i, j] = b[o] + \sum_{c=0}^{C_\text{in}-1} \sum_{u=0}^{k-1} \sum_{v=0}^{k-1} w[o, c, u, v] \cdot \texttt{xp}[n,\ c,\ i \cdot s + u,\ j \cdot s + v]
$$

for $0 \le i < H_\text{out}$ and $0 \le j < W_\text{out}$, where

$$
H_\text{out} = \left\lfloor \frac{H + 2p - k}{s} \right\rfloor + 1 \qquad W_\text{out} = \left\lfloor \frac{W + 2p - k}{s} \right\rfloor + 1
$$

Only [windows](concept:sliding-window-views) that lie completely inside `xp` are used. When $s$ does not divide $H + 2p - k$, the last rows of `xp` are in no window at all, and likewise for the columns.

The rest of the network turns `y` into one number, the loss $L$. You are not told how, only what backpropagation has brought to this layer: $\texttt{dy}[n, o, i, j] = \partial L / \partial y[n, o, i, j]$, an array of the shape of `y`. Compute the three gradients the layer owes:

- $\texttt{dx} = \partial L / \partial x$, of the shape of `x`;
- $\texttt{dw} = \partial L / \partial w$, of the shape of `w`;
- $\texttt{db} = \partial L / \partial b$, of the shape of `b`.

Every output is a bias plus a sum of products, each a weight times a pixel. By the [chain rule](concept:multivariable-chain-rule), each product sends one share back to its weight and one to its pixel, and the shares add up.

![The first Example below. The middle pixel (blue) lies in all four windows (purple). Each window sends back its $\texttt{dy}$ times the weight on that pixel, and the four shares add up to 9.](figure:shares)

## Task

```python
def solve(x: np.ndarray, w: np.ndarray, b: np.ndarray, s: int, p: int, dy: np.ndarray) -> np.ndarray
```

- `x`, `w`, `b` and `dy` are float64 arrays of the shapes above, with $1 \le N \le 8$, $1 \le C_\text{in}, C_\text{out} \le 16$, $1 \le H, W \le 1024$, $1 \le k \le 7$, $1 \le s \le 4$, $0 \le p < k$, and $k \le \min(H, W) + 2p$, so there is at least one window.
- The input has at most 1 048 576 numbers ($N \cdot C_\text{in} \cdot H \cdot W$), and all the windows of `xp` together hold at most 5 000 000 ($N \cdot C_\text{in} \cdot H_\text{out} \cdot W_\text{out} \cdot k^2$).
- `b` is given because it belongs to the layer. Whether any of the gradients needs it is for you to find out.
- Return one flat array of $N \cdot C_\text{in} \cdot H \cdot W + C_\text{out} \cdot C_\text{in} \cdot k \cdot k + C_\text{out}$ numbers: `dx`, then `dw`, then `db`, each flattened in row-major order, that is `np.concatenate([dx.ravel(), dw.ravel(), db])`.

## Judging

Every number must be within $10^{-6} \cdot \max(1, |\text{expected}|)$ of the reference. A wrong answer names the first wrong entry of each gradient and says which of the three are right.

## Example

```python
x = np.arange(1.0, 10.0).reshape(1, 1, 3, 3)    # [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
w = np.array([[[[1.0, 2.0], [0.0, -1.0]]]])
b = np.array([0.5])
dy = np.array([[[[1.0, 2.0], [3.0, 4.0]]]])
solve(x, w, b, 1, 0, dy)
# dx = [[1, 4, 4], [3, 9, 6], [0, -3, -4]]    dw = [[37, 47], [67, 77]]    db = [10]
# returned as [1, 4, 4, 3, 9, 6, 0, -3, -4, 37, 47, 67, 77, 10]
```

The 9 in the middle of `dx` is the sum in the figure. The weight `w[0, 0, 0, 0]` multiplies the top-left pixel of every window: $\texttt{dw}[0, 0, 0, 0] = 1 \cdot 1 + 2 \cdot 2 + 3 \cdot 4 + 4 \cdot 5 = 37$.

```python
x = np.array([[[[1.0, 2.0, 3.0, 4.0, 5.0]]]])   # one row of five pixels
w = np.array([[[[2.0]]]])                       # k = 1
dy = np.array([[[[10.0, 20.0, 30.0]]]])
solve(x, w, np.array([-1.0]), 2, 0, dy)
# dx = [[20, 0, 40, 0, 60]]    dw = [[220]]    db = [60]
```

With a stride of 2 this layer reads the pixels 1, 3 and 5 only. The other two cannot change the loss, so their gradient is 0.

The third sample is a small picture going through a stride-2 layer with two 3×3 filters, an edge detector and a box blur, under the loss $L = \tfrac{1}{2} \sum y^2$, whose gradient is $\texttt{dy} = y$.

## Note

- A Python loop over the windows is too slow: there can be a million of them. The usual way to do the work with matrix products is called **im2col**; the reverse step, for `dx`, is **col2im**.
- The step from `dy` to `dx` is also a layer of its own, the **transposed convolution** (`ConvTranspose2d` in PyTorch).
- **Check before you submit.** A [finite-difference check](concept:finite-difference-check) tests a gradient without knowing the answer. Take $L = \sum y \cdot \texttt{dy}$ with `dy` fixed, so that $\partial L / \partial y$ is exactly `dy`. Add a small $\varepsilon$ to one entry of `x`, `w` or `b`, then subtract it instead, and compute $L$ both times with a plain forward pass. $\dfrac{L_+ - L_-}{2\varepsilon}$ must agree with your gradient for that entry.
