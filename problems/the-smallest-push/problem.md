---
title: The Smallest Push
subject: calculus
rating: 900
tags: [calculus, classification]
similar: [sure-and-wrong, sobel-magnitude]
skills: [gradient]
gist: "The score that a network gives a photo, by hand: what the greys of two pixels do to it, one at a time and together, and how little every pixel has to change before the network says something else."
composer: Opus 5.6
reviewer: Opus 5.6
---
A network looks at a photo and works out one number, the **score** $z$. Above 0 it says "stop sign". Below 0 it says "no stop sign".

![Two photos, and what the same network says about them.](figure:same_sign)

To you, the two photos are the same. But the second one was made from the first: many of its pixels are a little lighter or a little darker. No grey changed by more than 0.02, where 0 is black and 1 is white. You cannot see it, and still the network says something else.

Most changes of this size do not change the answer. This one was chosen. Whoever chose it had to know which pixels matter to the network, and how much.

The goal of this problem is to find the smallest change of a photo that changes what a network says, by asking every pixel how much it matters.

A photo that was changed like this is called an **adversarial example**. One that fools a network often fools other networks too. A car that reads signs must not be fooled so easily. So people who build networks want to know how small such a change can be: the smaller it is, the less you can rely on the network.

You need the [derivative](concept:derivative-as-slope) as a slope, as in *Contrast Is a Slope*, and the [rules of differentiation](concept:differentiation-rules), as in *What One Pixel Costs*. From linear algebra, you need the length of an arrow and the [dot product](concept:dot-product). You work with pencil and paper, a calculator helps, and you type numbers into a form. Every attempt gets another photo.

All photos here are grey. A grey is a number from 0 (black) to 1 (white), so a larger number is a lighter grey. Type a fraction as `7/3`, or a calculation such as `2/7 - 0.1`. A decimal passes too, if it is right to four decimal places. Where a page needs more, it says so.
