---
title: Which Way Is Down
subject: calculus
rating: 1000
tags: [calculus, learning]
similar: [the-smallest-push, when-to-stop]
skills: [gradient, gradient-descent]
gist: "The loss of a model with two weights as a map: the steepest way down from four points, where one step of training lands, and three steps of a run in a narrow valley, all answered on the figure."
composer: Opus 5.6
reviewer: Opus 5.6
---
Training changes the weights of a model step by step, so that its mistakes get smaller. One number says how bad the mistakes are: the **loss**.

Suppose that a model has only two weights, $w_1$ and $w_2$. Then you can draw a map of its loss:

![A map of the loss. Every point is one pair of weights. The cross marks the pair with the smallest loss. S is where the training stands now.](figure:the_map)

Read it like a map of mountains, with the loss in place of the height. All points on one line have the same loss, and the number on the line says how large it is. Such a line is called a **level line**. Some lines have no number, so that the map stays readable.

You look at the map from above, so you see the lowest point at once. Training does not see the map. It knows only how steep the loss is around the point where it stands, in each direction, like somebody who walks down a mountain in thick fog. From this alone it chooses a step. Then it feels the ground again, and takes the next one.

The goal of this problem is to see, on a map of the loss, where the next step of training takes the two weights, and why training so often does not go straight to the lowest point.

A real network has millions of weights, and nobody can draw a map of its loss. But what you see here with two weights happens there too.

You need the gradient, the arrow made of the slope in each weight, as in *The Smallest Push*, and the [rules of differentiation](concept:differentiation-rules).

You answer on the map itself: you turn arrows and drag points. Most of it you read off by eye, and every page says how near is near enough. Every attempt gets other maps.

On all pages, **down** means to a smaller loss and **up** to a larger one, never to the bottom or the top of the page. One square of the grid is 1 wide and 1 high.
