---
title: Twenty layers
kind: code
libraries: [torch]
needs: [gpu]
time_budget: 40
mem_mb: 6144
samples: [0]
sample_expected: false
---
Here you train a network of twenty layers, first without batch normalisation, then with it. The pictures are glyphs like those of *From a Linear Classifier to a CNN*: ten kinds of bright drawing (a plus, a ring, an arrow, …), each anywhere on a darker 28×28 canvas, among a few short stray strokes, under uneven light and noise. There are 4000 training pictures, 400 of each class, and the class ids `0..9` are dealt to the glyphs anew in every test.

## The network is given

This time you do not design the network. The judge has one, and you hand in its weights. For one picture it computes:

```python
x = image / 51 - 1                            # a uint8 picture (28, 28) as one channel: mean about 0, spread about 1
for l in 1, 2, ..., 20:
    x = relu(a[l] * conv3x3(x, K[l]) + b[l])
    if l == 6 or l == 13:
        x = max_pool_2x2(x)                   # 28 → 14 → 7
f = the largest value of each channel         # a global max pool: 16 numbers
z = f @ W + c                                 # 10 class scores; the prediction is argmax(z)
```

- `conv3x3(x, K)` is PyTorch's `Conv2d` with a 3×3 kernel, padding 1 and no bias: a cross-correlation that keeps the size of the map. `K[1]` has shape `(16, 1, 3, 3)` and the other nineteen have shape `(16, 16, 3, 3)`.
- `a[l]` and `b[l]` have shape `(16,)`: after the convolution, every channel is multiplied by a number of its own and has a number of its own added.
- `W` has shape `(16, 10)` and `c` has shape `(10,)`.

That is 44 730 numbers. Nothing leads around a layer, and there is no normalisation layer anywhere.

## Try it plain first

Before anything else, build exactly this network in PyTorch and train it.

- The layers: `nn.Conv2d(c_in, 16, 3, padding=1)` and a ReLU, twenty times, with the two pools, the global max and `nn.Linear(16, 10)`. In the judge's terms `a` is 1 and `b` is the convolution's own bias. Leave the initial weights as PyTorch makes them.
- The training: scale the pictures as the judge does, take batches of 64, and use `AdamW` with a `OneCycleLR` schedule up to a learning rate of 0.01, for 20 epochs. That is a few seconds on a GPU.

This checkpoint's sample test, a `.npz` to download, holds the 4000 training pictures and 1000 labelled test pictures (`_test_images`, `_test_labels`) to measure on. Then:

1. Watch the loss from epoch to epoch.
2. Feed one batch through the untrained network and print, after every layer, how much its output differs from picture to picture: `h.std(dim=0).mean()` for an output `h` of shape `(64, 16, H, W)`.
3. Take fourteen of the twenty layers out, keeping two in front of each pool and two after the last, and train those six.

<!-- page -->

If you ran the experiment, you saw something like this.

- **The loss does not move.** It stays at 2.303, which is $\ln 10$: the loss of answering "one in ten" for every picture.
- **The pictures stop differing.** In the untrained network, the first layer's output differs from picture to picture by about 0.2 on average. After the fourth layer it is under 0.01, and after the tenth 0.00002. The last layer has nothing to classify.
- **Six layers train.** The same layers with the same recipe get between 98.0% and 99.6% of the test pictures right.

No single layer is broken. As PyTorch initialises it, each one hands on about a third of the difference between pictures that it receives. Four times in a row that is harmless; twenty times in a row it is $0.35^{20} \approx 10^{-9}$. The gradient shrinks in the same way on the way back, so the first layers are told nothing and never change. Another learning rate does not cure that.

What is missing is something that sets the scale again after every layer. Your layer does: whatever came before, a channel leaves it with mean $\beta$ and standard deviation $|\gamma|$. Put an `nn.BatchNorm2d(16)` between every convolution and its ReLU, change nothing else, and train again.

## Handing it in

The judge's network has no normalisation layers. It has `a[l]` and `b[l]`: one multiplication and one addition per channel after every convolution. That is enough. Work out what they must be, so that the judge's network computes exactly what your trained network computes in `model.eval()`.

## Task

```python
def solve(train_images: np.ndarray, train_labels: np.ndarray) -> np.ndarray
```

- `train_images` has shape `(4000, 28, 28)`, dtype `uint8`: 400 pictures of each class, shuffled. `train_labels` has shape `(4000,)`: their class ids, `0..9`.
- Train inside `solve` and return the judge's network as one flat real array of 44 730 numbers. For each layer in order: `K[l]` flattened in row-major order (PyTorch's own layout, so `conv.weight` as it is), then `a[l]`, then `b[l]`. After the twenty layers: `W` flattened row by row, then `c`. That is

```python
np.concatenate([K[1].ravel(), a[1], b[1], K[2].ravel(), a[2], b[2], ..., K[20].ravel(), a[20], b[20], W.ravel(), c])
```

numpy and PyTorch (`torch`, without torchvision) are available. The judge has an RTX 5060 Ti with 16 GB: train on `torch.device("cuda")`.

## Judging

Every test has 1000 hidden test pictures, drawn the same way as its training pictures. The judge runs the network above on them with your numbers, in float64, and a test passes when at least **97%** of the predictions are right. `solve` gets **40 seconds** per test, on the wall clock, for everything: moving the data to the GPU, training and packing the weights. The memory limit is 6 GB of RAM. There are 3 tests, run one after the other in the same process.

Training on a GPU is not exactly repeatable: the same code scores a few tenths of a percent differently from one run to the next. Leave yourself a margin.

## Note

- An `nn.BatchNorm2d` keeps $\gamma$ as `.weight`, $\beta$ as `.bias`, its running statistics as `.running_mean` and `.running_var`, and $\varepsilon$ as `.eps`.
- `nn.Linear(16, 10)` keeps its weights as `(10, 16)`. The judge wants `W` as `(16, 10)`.
- A convolution in front of the layer needs no bias. If you keep one, `b[l]` has to reproduce it too.
- **Check the hand-in before you submit.** Write the judge's forward pass yourself, run it on your flat array for a few hundred of the sample's test pictures, and compare its scores with those of your `model.eval()`. They must agree to four or five digits. If they do and the accuracy is still poor, compare `model.eval()` with `model.train()` on the same pictures.
- The reference is the plain network above with the twenty layers added and the biases of its convolutions dropped. It takes 4 to 6 seconds per test on an idle GPU and gets about 99.5% of the test pictures right (98.9% in its worst run of nine).
- The judge sees 44 730 numbers and not how you got them, so there are other ways to pass. Pass it with the layer you built: half of what this checkpoint has to teach is in the hand-in.
- The result page draws how much the pictures still differ after each of your twenty layers, and the test pictures the network got wrong.
