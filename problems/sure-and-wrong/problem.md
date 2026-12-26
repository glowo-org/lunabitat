---
title: Sure and Wrong
subject: calculus
rating: 1100
tags: [calculus, learning, classification]
similar: [what-one-pixel-costs, mlp-backprop, linear-to-cnn]
skills: [exponentials-and-sigmoid, differentiation-rules]
assumes: [differentiation-rules]
after_ac: [softmax-and-cross-entropy]
gist: "One yes-or-no score by hand: the sigmoid and its slope, how hard the squared error and the log-loss pull when the network is sure and wrong, the slope in one weight, and the log-loss of scores where the exponential overflows."
composer: Opus 5.6
reviewer: Opus 5.6
---
Look at a network that answers one question about a photo: is there a bird in it? The network works out one number, the **score** $z$. A high score means "bird", a low score means "no bird", and with a score of 0 it cannot tell. Then a curve called the **sigmoid** turns the score into a probability $p$: how sure the network is that there is a bird.

![What the network says about three photos: the score (orange), and the probability of a bird (blue). About the third photo it is sure, and wrong.](figure:three_photos)

Look at the third photo. The bird hangs from its branch, and the network is almost sure that there is no bird. This is the photo to learn the most from. Training gives every answer a cost, the **loss**: small for a good answer, large for a bad one. The slope of the loss says how hard the photo pulls its score to a better place.

This can go wrong in two ways. With one loss that looks reasonable, the third photo hardly pulls at all. With another one, a careless program prints `inf` when a score is far off, and after that the whole network can be lost.

The goal of this problem is to find out, in exact numbers, what a badly wrong score costs and how hard that cost pulls the score back, even where a careless program prints `inf`.

Networks often end in such a score. Many detectors give one to every box, to say whether there is an object in it. In reinforcement learning for large models, a reward model learns which of two answers people liked better, and there the sigmoid gets the difference of two scores.

You need the [differentiation rules](concept:differentiation-rules), as in *What One Pixel Costs*: above all powers, and a function inside a function. What you need of $e^x$ and of the logarithm is on the pages. You work with pencil and paper, a calculator helps, and you type numbers into a form. Every attempt gets other photos.

The logarithm here is always the natural one, $\ln$, which code calls `log`. Type a fraction as `7/20`; `ln(7/20)` and `exp(-2)` work as well. A decimal passes too, if it is right to four decimal places.
