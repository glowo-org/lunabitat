---
title: The best moment of a run
kind: answer
fields: [shorter, longer]
label_shorter: "The lowest validation loss of the shorter run, from $t = 0$ to $t = {{ T1 }}$"
label_longer: "The lowest validation loss of the longer run, from $t = 0$ to $t = {{ T2 }}$"
---
During a run, a program saves a copy of the network after every epoch. When the run is over, you keep the copy with the lowest validation loss, and throw the others away. So what counts is the lowest loss of the whole run.

Take the loss of checkpoint 1 again:

$$
L(t) = {{ show.loss }}
$$

Every epoch costs time and money. So there are two plans for this run:

- the shorter run ends after {{ T1 }} epochs;
- the longer run goes on, and ends after {{ T2 }} epochs.

![The two plans. Up to epoch {{ T1 }} they are the same run.](figure:two_plans)

How good is the network that you get from each of them?

## What to submit

- The lowest validation loss of the shorter run.
- The lowest validation loss of the longer run.

Type the losses, not the epochs. Do not round: both losses are short decimals.

<!-- hints -->
Picture each run as a piece of the curve.
<!-- /hints -->
