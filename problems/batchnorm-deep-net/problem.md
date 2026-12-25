---
title: Batch Normalisation, by Hand and in a Deep Network
subject: deep-learning
rating: 1600
tags: [learning, cnn]
similar: [mlp-backprop, conv-backward, linear-to-cnn]
skills: [batch-normalization, vanishing-gradients, convolutional-classifiers]
composer: Fable 5.2
reviewer: Opus 5.5
gist: One batch normalisation layer by hand in numpy (training-mode output and the gradients of x, gamma and beta), then a plain 20-layer CNN that stays at chance as PyTorch initialises it and trains with the layer added, handed in as weights with the running statistics folded into a scale and shift per channel (97% within a GPU time budget).
---
Open the code of almost any vision network of the last ten years and between each convolution and its ReLU there is one more line: a normalisation layer. `linear-to-cnn` used one and said in a sentence what it is for. This problem takes it apart.

**Batch normalisation** looks at one channel of a batch of feature maps at a time. It subtracts the channel's mean over the batch and divides by its standard deviation, so that the channel comes out with mean 0 and variance 1. Then it multiplies by a scale $\gamma$ and adds a shift $\beta$, two numbers per channel that are learned like any other weight.

The unusual part is where the mean and the standard deviation come from: the batch itself. What the layer does to one picture depends on the other pictures that happen to be in the batch with it. No layer you have met so far does that, and it shapes everything about this one: its gradient, the way it is trained, and the way it is used afterwards.

Part of the work is in numpy, by hand, and part is training in PyTorch on the judge's GPU, within a time budget.
