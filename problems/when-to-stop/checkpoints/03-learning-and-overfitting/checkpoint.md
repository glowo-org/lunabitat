---
title: Learning and overfitting
kind: answer
fields: [t, L]
label_t: "The moment $t$, in epochs, at which the validation loss is lowest"
label_L: "The validation loss at this moment"
---
Take another run. A simple model splits its validation loss into two parts, because two things happen at the same time:

- The network **learns**. What it has not learned yet is a part of the loss, ${{ show.falling }}$. This part gets smaller and smaller.
- The network **overfits**. This adds ${{ show.b }}$ to the loss in every epoch, so after $t$ epochs it has added ${{ show.climbing }}$.

![The two parts of your validation loss.](figure:two_parts)

The validation loss is the sum of the two parts:

$$
L(t) = {{ show.falling }} + {{ show.climbing }}
$$

It falls at first, and later it climbs. This run has no fixed end.

## What to submit

- The moment $t$ at which the validation loss is lowest. It may lie between two epochs.
- The validation loss at this moment.

You can type `ln` and `exp`. If you type decimals, round only at the end.

<!-- hints -->
At the lowest point, how steep is the sum?

<!-- hint -->
Look at what is in the exponent.
<!-- /hints -->
