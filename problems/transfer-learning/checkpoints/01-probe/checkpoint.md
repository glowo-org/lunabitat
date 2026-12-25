---
title: Twenty new runes
kind: code
time_budget: 20
mem_mb: 6144
samples: [0]
sample_expected: false
---
Twenty runes the backbone has never seen, in chalk, and **five pictures of each**: 100 training pictures. That is all the labelled data there is. Here you find out how far the backbone's features get you with so little.

## Try what you already have

Before you touch the backbone, find out what 100 pictures are worth without it. Download this checkpoint's sample test: its `.npz` holds the 100 training pictures and, as `_test_images` and `_test_labels`, 1000 labelled test pictures to measure on.

Train a CNN on the 100 pictures **from scratch**, as in *From a Linear Classifier to a CNN*:

- the network: the backbone's own architecture with fresh weights as PyTorch draws them (four blocks of `Conv2d(…, 3, padding=1, bias=False)`, `BatchNorm2d` and ReLU with 16, 32, 64 and 128 channels, a 2×2 max pool after each of the first three, a global max pool) and an `nn.Linear(128, 20)` on top;
- the training: `AdamW` with a `OneCycleLR` schedule up to 0.002, batches of 32, 100 epochs, every batch rolled by a random shift of up to 4 pixels each way.

Then measure its accuracy on the 100 training pictures and on the 1000 test pictures, and try to do better: more epochs, a wider network, another learning rate.

<!-- page -->

If you ran the experiment, you saw something like this.

- **It knows its 100 pictures and little else**: every training picture right, and about 60% to 70% of the test pictures.
- **Tuning helps, and it takes a lot of it.** The best single network we found from scratch gets 89% to 92%, with three times the epochs, batches of 16, a learning rate of 0.01 and thirty times PyTorch's usual weight decay.

Nothing in 100 pictures says that a rune with its corner a little out of place is the same rune, or that a stray stroke is not part of it. A network can only learn that from examples, and the backbone has seen 560 000. What it had to learn from them was not only its 200 runes: it was what a stroke is, how strokes meet, and what to ignore.

## A classifier on borrowed features

So leave the backbone exactly as it is, and train only what comes after it. The judge has this network:

```python
f = backbone(image)        # the 128 features, computed as the overview says, with the weights you were given
z = f @ W + c              # 20 class scores; the prediction is argmax(z)
```

`W` has shape `(128, 20)` and `c` has shape `(20,)`. They are the only numbers the judge does not have, and you hand them in. A linear layer trained on the features of a frozen network is called a **linear probe**.

## Task

```python
def solve(backbone: np.ndarray, train_images: np.ndarray, train_labels: np.ndarray) -> np.ndarray
```

- `backbone` has shape `(97872,)`, dtype `float32`: the backbone's weights, laid out as the overview says.
- `train_images` has shape `(100, 32, 32)`, dtype `uint8`: 5 pictures of each class, shuffled. `train_labels` has shape `(100,)`: their class ids, `0..19`.
- Return one real array of shape `(129, 20)`: rows `0..127` are `W`, the last row is `c`.

numpy and PyTorch (`torch`, without torchvision) are available. The judge has an RTX 5060 Ti with 16 GB, though this checkpoint hardly needs it.

## Judging

Every test has 1000 hidden test pictures, 50 of each of its runes, drawn the same way as its training pictures. The judge computes the features `f` of each with the backbone, in numpy and float64, then

```python
z = f @ weights[:128] + weights[128]
```

and takes `argmax(z)`. A test passes when at least **93%** of the 1000 are right. There are 3 tests, each with its own twenty runes, and `solve` gets **20 seconds** for each. The memory limit is 6 GB of RAM.

The sample's `.npz` holds more than a hidden test shows you: besides `_test_images` and `_test_labels`, the judge's own features of the sample's pictures, `_train_features` of shape `(100, 128)` and `_test_features` of shape `(1000, 128)`.

## Example

One value through a normalisation layer of the backbone. With $\gamma = 1.5$, $\beta = 0.1$, a running mean of $0.5$ and a running variance of $0.25$, the value $z = 2$ becomes

$$1.5 \cdot \frac{2 - 0.5}{\sqrt{0.25 + 0.00001}} + 0.1 = 4.59991$$

## Note

- **Check the loading before you train anything.** Build the backbone as a PyTorch module, copy the numbers into it, and compare its features of the sample's training pictures with `_train_features`. They must agree to three or four digits (the judge works in float64, PyTorch in float32). If they do not, look at the scaling of the picture, at the order of the four vectors of a normalisation layer, and at whether the model is in `eval()` mode.
- A module is in training mode until you call `model.eval()`. In training mode a `BatchNorm2d` ignores the running mean and variance you loaded and normalises with the statistics of the batch in front of it. The slip costs little here; do not count on that anywhere else.
- The features never change, so compute them once: everything this checkpoint trains, it trains on an array of shape `(100, 128)`.
- `nn.Linear(128, 20)` keeps its weights as `(20, 128)`. The judge wants `W` as `(128, 20)`: transpose, do not reshape.
- The judge sees 2580 numbers, not how you found them. The reference trains a [softmax regression](concept:softmax-and-cross-entropy) from zero weights on the features as they come, and gets about 98%.
- The result page draws the test pictures your layer got wrong, and two rows that compare the pixels of a picture with its features. Look at those two rows also when you pass.
