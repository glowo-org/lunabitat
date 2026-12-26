## The probability is enough

The sigmoid is a power with something inside: $p = u^{-1}$, with $u = 1 + e^{-z}$. The outer slope is $-u^{-2}$. The inner slope is $-e^{-z}$, because $-z$ has the slope $-1$. The chain rule multiplies the two, and the two minus signs cancel:

$$
\sigma'(z) = -\frac{1}{(1 + e^{-z})^2} \cdot (-e^{-z}) = \frac{e^{-z}}{(1 + e^{-z})^2}
$$

Now split this fraction into two:

$$
\sigma'(z) = \frac{1}{1 + e^{-z}} \cdot \frac{e^{-z}}{1 + e^{-z}} = p\,(1 - p)
$$

The first one is $p$. The second one is what is missing from $p$ to 1, since the two add up to 1. So you do not need the score at all to know the slope there: the probability is enough.

At $z = \ln {{ k }}$ the probability is ${{ show.pk }}$, and the slope is

$$
{{ show.pk }} \cdot {{ show.qk }} = {{ show.slope }}
$$

The slip is to lose one of the two minus signs. Then the slope comes out negative. But the sigmoid climbs everywhere, so its slope is never below 0.

For the slope ${{ show.s }}$ you need $p\,(1 - p) = {{ show.s }}$: two numbers that add up to 1 and have this product. Here ${{ show.s_den }} = {{ show.s_n }} \cdot {{ show.s_n }}$, so look for two whole numbers that add up to {{ show.s_n }} and have the product {{ show.s_num }}: {{ show.s_a }} and {{ show.s_b }}. The two probabilities are ${{ show.u }}$ and ${{ show.v }}$, and their scores are the logarithms of their odds:

$$
{{ show.zu }} \approx -{{ show.z_far }} \qquad {{ show.zv }} \approx {{ show.z_far }}
$$

![Left: the sigmoid. Right: its slope at every score. Green: your two scores with the slope ${{ show.s }}$. Orange: the score $\ln {{ k }}$.](figure:slope_of_the_sigmoid)

## Flat at both ends

The slope is largest at the score 0, where it is $\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$. Far out on both sides, $p$ or $1 - p$ is almost 0, and the product is almost 0 too. There the score can move a lot, and the probability hardly changes.

## Next

On the flat parts, the network is sure. What happens when it is sure and wrong?
