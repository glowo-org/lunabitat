---
title: The corners, a second time
kind: code
time_budget: 90
mem_mb: 6144
samples: [0]
sample_expected: false
---
The same cards, drawn the same way: 1000 new training pictures and 500 new test pictures. One thing changes, and it is the bar:

- a corner is now found only when your point is within **half a pixel** of the true one, and **85%** of the corners have to be.

A scanner app needs this. It flattens the page with a homography computed from the four corners, and two pixels of error at the corners of a card 30 pixels wide leave its lines of text visibly tilted.

## Try what you already have

Before you write anything new, find out how far the network of checkpoint 1 is from this bar. Download this checkpoint's sample test (its `.npz` holds the true corners of its test pictures as `_test_points`) and train your solution on it as it is. Then:

1. count the test corners it puts within 0.5 pixels;
2. compare its median error on the test pictures with its median error on the pictures it was trained on;
3. train it for twice as many epochs, and compare the two again.

<!-- page -->

If you ran the experiment, you saw something like this. About one test corner in 25 is within half a pixel. The median error is 2 pixels on the test pictures and half a pixel on the training pictures, and with twice the epochs the second number falls to 0.15 while the first does not move. The network gets to know its 1000 pictures by heart, and that does not carry over to new ones.

Mirrored and shifted copies of the pictures help, but even with ten times as many epochs this network stays short of the bar. The trouble is not what the convolutions see. It is how the answer is read out of them.

## A map for every corner

The last feature map of your network was already a map of the picture: a feature that responds to a top-left corner responds *in the cell where that corner is*. So let the output be a map as well: one per corner, high where the corner is and low everywhere else. Such a map is called a **heatmap**. A 1×1 convolution turns the last feature maps into four heatmaps, and the network is convolutions from end to end.

What remains is reading a position off a heatmap $h$ with $H$ rows and $W$ columns. The cell with the largest value is only a whole cell. The **soft-argmax** uses the whole map: a [softmax](concept:softmax-and-cross-entropy) over its cells, then the mean position.

$$
p[i, j] = \frac{\exp(h[i, j])}{\sum_{k, l} \exp(h[k, l])} \qquad \text{a softmax over all } H \cdot W \text{ cells of the one map}
$$

$$
\hat{x} = \sum_{i, j} p[i, j] \cdot j \qquad \hat{y} = \sum_{i, j} p[i, j] \cdot i \qquad \text{both sums over all cells}
$$

$p$ is a probability for every cell ($i$ is the row, $j$ the column), and the mean $(\hat{x}, \hat{y})$ is rarely a pair of whole numbers. Every step can be differentiated, so the loss may compare $(\hat{x}, \hat{y})$ with the true corner directly.

A heatmap may be coarser than the picture, when the network has pooled on the way. Cell $j$ of a map at stride $s$ covers the pixels $s \cdot j \ldots s \cdot j + s - 1$, so its centre is at the pixel coordinate $s \cdot j + (s - 1)/2$.

## Task

```python
def solve(train_images: np.ndarray, train_points: np.ndarray, test_images: np.ndarray) -> np.ndarray
```

Exactly as in checkpoint 1:

- `train_images` has shape `(1000, 96, 96)`, dtype `uint8`.
- `train_points` has shape `(1000, 4, 2)`, dtype `float32`: the four corners of every training picture, in the order top-left, top-right, bottom-right, bottom-left, each as `(x, y)`.
- `test_images` has shape `(500, 96, 96)`, dtype `uint8`, drawn the same way.
- Train a network inside `solve` and return a real array of shape `(500, 4, 2)`: the corners of every test picture, in the same order, each as `(x, y)`.

numpy and PyTorch (`torch`, without torchvision) are available. Train on `torch.device("cuda")`.

## Judging

A corner is found when your point is within **0.5 pixels** of the true one. A test passes when at least **85%** of its 2000 corners are found. `solve` gets **90 seconds** per test, on the wall clock, for everything. The memory limit is 6 GB of RAM. There are 3 tests, run one after the other in the same process.

Training on a GPU is not exactly repeatable: the same code scores up to a percent differently from one run to the next. Leave yourself a margin.

## Example

A 3×3 heatmap, small enough to do by hand. Take $h = \log(w)$ with

```
w = [[1, 1, 1],
     [1, 4, 2],
     [1, 1, 1]]
```

The softmax of $h$ is $p = w / 13$. The columns of $p$ sum to $3/13, 6/13, 4/13$ and the rows to $3/13, 7/13, 3/13$, so

$$
\hat{x} = \frac{0 \cdot 3 + 1 \cdot 6 + 2 \cdot 4}{13} = 1.0769 \qquad \hat{y} = \frac{0 \cdot 3 + 1 \cdot 7 + 2 \cdot 3}{13} = 1.0
$$

The largest cell is row 1, column 1, and the heavier cell on its right pulls the answer a little that way. If this were a heatmap at stride 2, the point in the picture would be $(2 \cdot 1.0769 + 0.5, 2 \cdot 1.0 + 0.5) = (2.654, 2.5)$.

## Note

- A hard argmax, the cell with the largest value, cannot pass, however good the heatmap. Its whole pixel is close enough only when the corner lies in the circle of radius 0.5 around the pixel's centre, and that circle is $\pi/4$ = 78.5% of the pixel.
- The soft-argmax can place a point between cells, but only as well as the values of the cells allow. A 12×12 map is too coarse for this bar, and one at half the resolution of the picture is fine enough.
- Yet a cell must also see far: what lies around a corner decides whether it belongs to the card or to a pen, and which of the four it is. Pooling gives a cell a wide view and a coarse map. You can have both: after pooling, upsample again, and before the next convolution join each upsampled map with the map of the same size from the way down, along the channels.
- The softmax runs over the cells of each map separately: $p$ must sum to 1 for every picture and every corner. Run it along the wrong axis and nothing fails, the points are just wrong.
- 1000 pictures are not many. A mirrored card is still a card, but its top-left corner has become its top-right one.
- The reference takes about 17 seconds per test on an idle GPU and finds about 93% of the corners.
- Compare the soft-argmax's point with the true corner by an L1 loss, in pixels. A squared error pushes a point less the closer it gets: the reference trained that way finds about three corners in four.
