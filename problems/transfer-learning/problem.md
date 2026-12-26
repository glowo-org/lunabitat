---
title: A Backbone Someone Else Trained
subject: deep-learning
rating: 1700
tags: [learning, cnn]
similar: [linear-to-cnn, batchnorm-deep-net]
skills: [transfer-learning]
composer: Fable 5.2
reviewer: Opus 5.6
gist: Use a small pretrained CNN, given as an array of weights, on runes it has never seen, first as frozen features with a linear layer trained on five chalk pictures per rune and handed in as weights (93%), then on runes drawn with a hollow pen from eight pictures each, where the frozen backbone falls short and the whole network is fine-tuned in PyTorch and handed in as weights, running statistics included (87% within a GPU time budget).
libraries: [torch]
needs: [gpu]
---
Almost no vision system you will read about starts from nothing. A detector, a segmentation network, a model that reads X-rays: each begins as a **backbone**, a network that somebody has already trained on a large task (most often on the million photographs of ImageNet), and carries on from its weights, because its own task often comes with few labelled pictures. Using what one task taught a network for another task is called **transfer learning**.

The goal of this problem is to know what such borrowed training is worth. You get a small backbone and a handful of pictures of your own. How much of your task has the backbone already learnt, and how far should your few pictures be allowed to change it?

![The backbone (blue) comes trained. Its own last layer is cut off (dashed), and a new one for your runes (orange) takes its place.](figure:borrowed)

## The pictures

Every picture is 32×32 and grey and shows one **rune**: 4 to 6 straight strokes between neighbouring points of a 3×3 grid, drawn in chalk, bright on dark. No two drawings of a rune are alike. The points of the grid wobble, as in handwriting. The size (8 to 17 pixels across), the stroke width and the light vary, the rune is stretched by up to 15% along each axis and turned by up to 15° either way, and its centre lies anywhere at least 10 pixels from every edge. There is sensor noise, and 2 to 5 short stray strokes lie around the rune, sometimes across it.

## The backbone

Somebody has trained a small CNN to tell **200 runes** apart, on 560 000 pictures of them. It gets 99.2% of new pictures of those runes right. Its last layer, the one with a score for each of the 200 runes, has been cut off. What remains is the backbone: it turns a picture into 128 numbers, its **features**.

```python
x = image / 51 - 1                        # a uint8 picture (32, 32) as one channel: this scaling, no other
for l in 1, 2, 3, 4:
    x = relu(bn[l](conv3x3(x, K[l])))
    if l < 4:
        x = max_pool_2x2(x)               # 32 → 16 → 8 → 4
f = the largest value of each channel     # a global max pool: 128 numbers
```

- `conv3x3(x, K)` is PyTorch's `Conv2d` with a 3×3 kernel, padding 1 and no bias: a cross-correlation that keeps the size of the map. `K[1]` has shape `(16, 1, 3, 3)`, `K[2]` has `(32, 16, 3, 3)`, `K[3]` has `(64, 32, 3, 3)` and `K[4]` has `(128, 64, 3, 3)`.
- `bn[l]` is a [batch normalisation layer](concept:batch-normalization) as it is *used*, not as it is trained (*Batch Normalisation, by Hand and in a Deep Network*). It has four numbers per channel: a scale $\gamma$, a shift $\beta$, and the running mean $\mu$ and running variance $\sigma^2$ it recorded while the backbone was trained. For a value $z$ of a channel:

$$\mathrm{bn}(z) = \gamma \, \frac{z - \mu}{\sqrt{\sigma^2 + 10^{-5}}} + \beta$$

That is `nn.BatchNorm2d` in `eval()` mode, with $\gamma$ as its `.weight`, $\beta$ as its `.bias`, $\mu$ as `.running_mean` and $\sigma^2$ as `.running_var`.

You get the backbone as one flat `float32` array of 97 872 numbers, `backbone`. For each block in order it holds `K[l]` flattened in row-major order (PyTorch's own layout, so `conv.weight` as it is), then $\gamma$, $\beta$, $\mu$ and $\sigma^2$ of the block:

```python
np.concatenate([K[1].ravel(), gamma[1], beta[1], mean[1], var[1], K[2].ravel(), gamma[2], beta[2], mean[2], var[2], ..., K[4].ravel(), gamma[4], beta[4], mean[4], var[4]])
```

The four blocks take 208, 4736, 18 688 and 74 240 numbers.

## The new runes

You also get a few labelled pictures of **20 runes the backbone has never seen**. Every test picks its own twenty and deals the class ids `0..19` anew. You hand in a classifier that stands on the backbone, and the judge runs it on pictures you have not seen.

Your code runs on the judge's GPU within a time budget, with numpy and PyTorch (`torch`, without torchvision).
