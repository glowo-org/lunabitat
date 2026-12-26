---
title: The slope of the sigmoid
kind: answer
fields: [slope, zs]
label_slope: "The slope of the sigmoid at the score $z = \ln {{ k }}$"
label_zs: "The two scores at which the slope of the sigmoid is ${{ show.s }}$, in either order"
up_to_zs: order
---
Training moves the score of a photo in small steps. What does a small step of the score do to the probability? The slope of the sigmoid tells you: it is the change of $p$ for each 1 that the score grows. In other words, it is the derivative of

$$
\sigma(z) = \frac{1}{1 + e^{-z}}
$$

with respect to $z$.

You need one slope that is new here, and it is the easiest one of all. **The slope of $e^x$ is $e^x$ itself.** Where this curve is 20 high, its slope is 20. No other base has this: that is what is special about the number $e$.

![The sigmoid, and the score $\ln {{ k }}$ on it.](figure:your_score)

## What to submit

- The slope of the sigmoid at the score $z = \ln {{ k }}$.
- The two scores at which the slope of the sigmoid is ${{ show.s }}$, in either order.

<!-- hints -->
$1 + e^{-z}$, to which power?

<!-- hint -->
The slope, written with $p$ alone?
<!-- /hints -->
