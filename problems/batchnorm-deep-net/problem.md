---
title: Batch Normalisation, by Hand and in a Deep Network
subject: deep-learning
rating: 1600
tags: [learning, cnn]
similar: [mlp-backprop, conv-backward, linear-to-cnn]
skills: [batch-normalization, vanishing-gradients, convolutional-classifiers]
composer: Fable 5.2
reviewer: Opus 5.6
gist: One batch normalisation layer by hand in numpy (training-mode output and the gradients of x, gamma and beta), then a plain 20-layer CNN that stays at chance as PyTorch initialises it and trains with the layer added, handed in as weights with the running statistics folded into a scale and shift per channel (97% within a GPU time budget).
---
Open the code of almost any vision network of the last ten years, and between each convolution and its ReLU there is one more line: a normalisation layer. Take those lines out, and a deep network may learn nothing at all.

**Batch normalisation** looks at one channel of a batch of feature maps at a time. It subtracts the channel's mean over the batch and divides by its [standard deviation](concept:variance), so that the channel comes out with mean 0 and variance 1. Then it multiplies by a scale $\gamma$ and adds a shift $\beta$, two numbers per channel that are learned like any other weight.

![The feature maps of a batch of four pictures. All the numbers of a channel, in all the pictures, share one mean and one standard deviation.](figure:one_channel)

So what the layer does to one picture depends on the other pictures of the batch. The goal of this problem is to know what a network gains from that, and what it costs: every channel keeps its scale, however deep the network is, but after training the layer has to work without a batch.

Part of the work is in numpy, by hand, and part is training in PyTorch on the judge's GPU, within a time budget.
