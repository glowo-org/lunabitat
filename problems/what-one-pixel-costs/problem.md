---
title: What One Pixel Costs
subject: calculus
rating: 1000
tags: [calculus, detection, geometry]
similar: [contrast-is-a-slope, box-iou]
skills: [differentiation-rules]
gist: "How fast the IoU and the centre distance of a box get worse, by hand, while the object under it changes size or slides away: what each part of the formula costs, and where the slope has a given value."
composer: Opus 5.6
reviewer: Opus 5.6
---
Somebody labels a video. On one frame they draw a box around a car, and then they stop. The box stays where it is. The car drives on.

![The same box (blue) on three frames, and the box that would fit the car there (orange).](figure:left_behind)

Two numbers say how good the old box still is. The [IoU](concept:intersection-over-union) is the area that the two boxes share, divided by the area that they cover together. It is 1 when they are the same, and 0 when they do not touch. The **centre distance** is how many pixels lie between their centres. Programs that follow an object through a video, called **trackers**, are often compared by both.

Both scores get worse while the car drives on. But how fast? What does one more pixel cost? That is a slope, and you know how to find one with a small step. The trouble is the formula: the IoU is a fraction with areas at the top and at the bottom, and the distance is a root. With a step in it, such a formula gets very long.

The goal of this problem is to know how fast a box gets worse, by either score, without the long calculation. A long formula is a few simple ones put together. When you know the slopes of the simple ones, there is a rule for each way of putting them together, and it gives you the slope of the whole.

Training does the same. A network is one very long formula. A program takes it apart into simple ones, and so it finds out how each weight should change.

You need the [derivative](concept:derivative-as-slope) as a slope, as in *Contrast Is a Slope*. You work with pencil and paper, a calculator helps, and you type numbers into a form. Every attempt gets other boxes.

From here on, "the box" is the blue one, which never moves. "The object" is the orange one, which fits the car on the frame you look at. Lengths are in pixels. Time is counted in frames, from the frame on which the box was drawn. The object moves at a steady speed, also between two frames. Type a fraction as `7/3`. A decimal passes too, if it is right to four decimal places.
