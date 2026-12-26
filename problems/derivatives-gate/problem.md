---
title: One Weight, Five Questions
subject: calculus
rating: 1300
tags: [calculus, learning]
similar: [contrast-is-a-slope, what-one-pixel-costs, sure-and-wrong, when-to-stop, how-far-a-line-holds]
skills: [derivative-as-slope, differentiation-rules, exponentials-and-sigmoid, minima-and-maxima, taylor-approximation]
gist: "Gate of the derivatives block, by hand on one weight of a network: the slope of its loss from three measurements, the two parts of the slope of a score divided by a length, the slope of a log-loss and the change that brings a probability to a goal, the lowest loss in two ranges, and the loss after one training step by the line and by the parabola."
composer: Opus 5.6
reviewer: Opus 5.6
---
A trained network has learned a lot, and people often want to teach it one more thing. To train all of it again is slow and expensive, because a large network has millions or billions of numbers to change, its **weights**. So they **freeze** most of them: these weights stay as they are, and only a few may still change.

This problem goes to the extreme: every weight of a network is frozen, except one. It is called $w$, and you can turn it up and down like a knob.

![A small network. Every weight is a line. The thick one is $w$, all the others are frozen.](figure:one_weight)

Now one number decides how well the network does, and how large its **loss** is. The loss says how bad the answers are: small is good, large is bad. What happens when you turn $w$ a little?

This problem is the **gate** of the block *Derivatives of one variable*, the first block of the calculus track. Its goal is to show whether you can say, without help, what turning this one weight does. So its questions come without explanations. If you know derivatives already, skip the practice problems of the block and start here.

An attempt gives you one weight $w$. Every page says what is known about the network this time, and every attempt gets other numbers. A **turn** is a change of $w$, with its sign: after a turn of $-0.7$, the weight is smaller by $0.7$.

When your answer to a question does not pass, the question names the skill to work on. Do the practice problem for that skill, then come back for a new weight.

You work by hand, and a calculator helps. The logarithm is the natural one, $\ln$. Type a fraction as `7/3`; `sqrt(2/3)` and `ln(3)/2` work as well. A decimal passes too, if it is right to four decimal places.
