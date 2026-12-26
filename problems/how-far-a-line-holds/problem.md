---
title: How Far a Line Holds
subject: calculus
rating: 1400
tags: [calculus, generative-models, reinforcement-learning, numerics]
similar: [when-to-stop, what-one-pixel-costs, response-curve-fit]
skills: [taylor-approximation]
gist: "A curve near one point, replaced by its tangent and then by a parabola: what a step along each of them misses, by hand, how long a step may be, and e^u - 1 - u in code without losing its digits."
composer: Opus 5.6
reviewer: Opus 5.6
---
An image generator starts from pure noise, and takes the noise away in steps. The part of the program that takes the steps is called the **sampler**. Follow one pixel on this way. While the noise falls, its grey value moves along a curve.

The sampler does not see this curve. It stands at one point of it, and there it knows only the grey value and the slope. So it goes straight on, along a line, to the next noise level.

![One pixel. Blue: the curve that it should follow. Orange: a sampler that gets rid of the noise in two long steps.](figure:straight_steps)

With many short steps, the sampler stays close to the curve. But for every step a large network has to run once, so people want few steps, and long ones. The longer the step, the further the curve has bent away from the line. A parabola can follow it a little longer, because it bends too. But after a while it is wrong as well.

The goal of this problem is to put a line or a parabola in the place of a curve near one point, and to know how far from there you can trust it.

Programs do this all the time, wherever a curve is unknown or too expensive to follow. And sometimes the small gap between a curve and its line is the very number that people want. In reinforcement learning for large models, such a gap says how far training has moved the model.

You need the [tangent](concept:derivative-as-slope), as in *Contrast Is a Slope*, and the [rules of differentiation](concept:differentiation-rules), as in *What One Pixel Costs*. You also need [$e^x$](concept:exponentials-and-sigmoid), as in *Sure and Wrong*. Most of the work is with pencil and paper, and you type numbers into a form. A calculator helps. There is also a short function to write in numpy. Every attempt gets another pixel.

A grey value goes from 0 (black) to 255 (white). Here it does not have to be whole: 200.4 lies between 200 and 201, and you should type it like that. Type a fraction as `7/3` and a root as `sqrt(2/3)`. A decimal passes too, if it is right to four decimal places.
