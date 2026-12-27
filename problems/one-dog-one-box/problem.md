---
title: One Dog, One Box
subject: cv
rating: 800
tags: [detection, metrics]
similar: [average-precision, nms, box-iou]
skills: [average-precision]
gist: "Say of every box of a detector whether it is a find or a false alarm, at a loose and at a strict overlap threshold, by marking lines in a list."
composer: Opus 5.6
reviewer: Opus 5.6
---
A **detector** is a network that looks at a photo and draws a box around everything it was trained to find. The detector in this problem looks for dogs. It gives every box a **score** from 0 to 1. The higher the score, the surer the detector is that there is a dog in the box.

How good is such a detector? To find out, you need photos in which somebody has drawn a box around every dog by hand. Then you compare the boxes of the detector with the boxes drawn by hand.

![A photo with two dogs. Dashed: the boxes drawn by hand. Blue: the boxes of a detector, numbered from the highest score down.](figure:two_dogs)

This looks easy, until you do it. The detector has drawn five boxes, and there are only two dogs. Box 4 is around a bush, so it is wrong. But boxes 1 and 3 are both on the left dog. Are both of them right? And box 2 holds only the front half of the other dog. Is that enough?

Two people can give two different answers here. Then they judge the same detector differently, and nobody can say which of two detectors is better. So there is a rule. It decides for each box whether the detector has found a dog, or whether the box is a false alarm.

The goal of this problem is to apply this rule by hand: to say of every box of a detector whether it counts as a find or as a false alarm. Whatever a detector looks for, dogs or cars or tumours, the numbers that say how good it is are made from this decision.

You need one thing from before: the [IoU of two boxes](concept:intersection-over-union). It says how much they overlap, from 0 (they share nothing) to 1 (they are the same box). All IoUs are given, so you do not compute any.

There is no code to write. You read a list and mark lines in it. Every attempt gets another photo.
