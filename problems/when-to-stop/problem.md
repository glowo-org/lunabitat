---
title: When to Stop
subject: calculus
rating: 1200
tags: [calculus, learning, reinforcement-learning]
similar: [sure-and-wrong, what-one-pixel-costs, otsu-threshold]
skills: [minima-and-maxima, exponentials-and-sigmoid]
assumes: [exponentials-and-sigmoid]
gist: "The best moment to stop, by hand: the lowest loss of a training run, the epoch at which learning and overfitting cancel, and when to take a reward that grows while it loses worth."
composer: Opus 5.6
reviewer: Opus 5.6
---
A network learns from photos. It goes through all of them again and again, and one pass through all of them is called an **epoch**. The **loss** is a number that says how bad its answers are, so training should make it small.

But small on which photos? You want a network that is good on new ones. So you keep some photos apart. The **validation loss** is the loss on photos that the network does not learn from.

![One training run. Gray: the loss on the photos that the network learns from. Blue: the validation loss.](figure:one_run)

On the photos that it learns from, the network keeps getting better. On the others it gets better at first, and then worse again, because it begins to memorise the photos that it learns from. This is called **[overfitting](concept:overfitting)**.

So a run can be too short, and it can also be too long. And while you wait, you see only the past. The validation loss has climbed for a few epochs now. Is the best moment over, or does a better one still come?

The goal of this problem is to find the best moment to stop, and to be sure that no other moment is better. Here a formula gives you the whole curve, even the part that a real run has not reached yet.

A long run of a large model costs a lot of money, so people watch its validation loss closely. The question also comes up inside reinforcement learning, where a program often has to choose: a reward now, or a larger one later?

You need the [rules of differentiation](concept:differentiation-rules), as in *What One Pixel Costs*, and [$e^x$ and the logarithm](concept:exponentials-and-sigmoid), as in *Sure and Wrong*. You work with pencil and paper, a calculator helps, and you type numbers into a form. Every attempt gets other curves.

A moment $t$ may lie between two whole numbers: $t = 7.5$ is the middle of the eighth epoch. The logarithm is the natural one, $\ln$, which code calls `log`. Type a fraction as `7/3`; `3*ln(2)` and `exp(-2)` work as well. A decimal passes too, if it is right to four decimal places.
