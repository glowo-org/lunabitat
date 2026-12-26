---
title: Score and probability
kind: answer
fields: [z, p2, grow]
label_z: "The score $z$ of the first photo, where $p = {{ show.p0 }}$"
label_p2: "The probability that the first photo gets after its score has grown by $\ln {{ k0 }}$"
label_grow: "How much the score of the second photo must grow, so that its probability goes from ${{ show.start }}$ to ${{ show.goal }}$"
---
The network gives a photo the score $z$. The **sigmoid**, written $\sigma$, turns it into the probability of a bird:

$$
p = \sigma(z) = \frac{1}{1 + e^{-z}}
$$

Here $e \approx 2.718$, and $e^{-z} = \frac{1}{e^z}$ is always above 0. So $p$ stays between 0 and 1, whatever the score is.

![The sigmoid. The dashed line is at the probability of your first photo.](figure:your_probability)

Sometimes you know the probability, and you want the score. For the way back you need the **natural logarithm** $\ln$. It undoes the exponential, and it turns products into sums:

$$
\ln(e^x) = x \qquad e^{\ln a} = a \qquad \ln(a \cdot b) = \ln a + \ln b
$$

So $\ln 100$ is the exponent that makes $e$ into 100: $e^{4.605} \approx 100$, so $\ln 100 \approx 4.605$.

## Two photos

- For the first photo, the network gives the probability ${{ show.p0 }}$. Then it is trained a little more, and the score of this photo grows by $\ln {{ k0 }}$.
- The second photo shows a bird, but the network gives it only the probability ${{ show.start }}$. After more training, it should be ${{ show.goal }}$.

## What to submit

- The score of the first photo, before it grows.
- The probability of the first photo, after its score has grown by $\ln {{ k0 }}$.
- How much the score of the second photo must grow to take its probability from ${{ show.start }}$ to ${{ show.goal }}$.

You can type a logarithm as `ln(7/20)`.

<!-- hints -->
How large is $e^{-z}$ for the first photo?

<!-- hint -->
The score grows by $\ln {{ k0 }}$: what happens to $e^{-z}$?
<!-- /hints -->
