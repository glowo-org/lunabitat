---
title: Scores that break the program
kind: answer
fields: [losses]
label_losses: "The log-losses of the photos A, B, C and D, from top to bottom, with the scores {% for q in photos %}${{ q.z | num }}$ ({% if q.bird %}bird{% else %}no bird{% endif %}){% if not loop.last %}, {% endif %}{% endfor %}"
---
After a few training steps that were too large, the scores of a network can be in the hundreds. Here are four photos, each with its label and the score that the network gives it:

![Your four photos.](figure:four_photos)

As before, the log-loss is $-\ln p$ for a photo with a bird and $-\ln(1 - p)$ for a photo without one, with $p = \frac{1}{1 + e^{-z}}$. A program that follows this definition looks like this:

```python
p = 1 / (1 + np.exp(-z))
loss = -np.log(p) if bird else -np.log(1 - p)
```

For photo{% if show.two %}s{% endif %} {{ show.broken }} it prints `inf`. The reason is the way a computer keeps numbers: only up to about $1.8 \cdot 10^{308}$, and only about 16 digits of each. For {% if show.two %}scores{% else %}a score{% endif %} this far out on the wrong side, `p` comes out as exactly 0 or exactly 1, and then the program takes the logarithm of 0.

But the loss itself is not infinite. For every score it is an ordinary number, and for these four you can find it.

## What to submit

The log-losses of the photos A, B, C and D, in this order, each right to four decimal places. You can use `ln` and `exp`. But the form has the same limits, so it refuses `exp({{ show.large }})`.

<!-- hints -->
The logarithm of a fraction?

<!-- hint -->
Next to a power of $e$, when does the $1$ count?
<!-- /hints -->
