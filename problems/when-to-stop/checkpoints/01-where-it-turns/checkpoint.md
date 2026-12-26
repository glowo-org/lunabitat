---
title: Where the loss turns
kind: answer
fields: [valley, hump]
label_valley: "The epoch $t$ of the valley, where the loss stops falling and begins to climb"
label_hump: "The epoch $t$ of the hump, where the loss stops climbing and begins to fall"
---
This is the validation loss of a training run. A real curve shakes a little from epoch to epoch. Here somebody has laid a smooth curve through it, and found a formula:

$$
L(t) = {{ show.loss }}
$$

$L$ is the loss, and $t$ is the time since the start, in epochs.

![The validation loss of your run. The axes have no numbers: where the curve turns is for you to find.](figure:your_run)

At first the network learns, and the loss falls. Then it overfits, and the loss climbs. And then the loss falls once more. Some real networks do this too, and it is called **double descent**.

So the curve turns twice:

- in the **valley**, it stops falling and begins to climb;
- on the **hump**, it stops climbing and begins to fall.

## What to submit

- The epoch $t$ of the valley.
- The epoch $t$ of the hump.

<!-- hints -->
At a turn, how steep is the curve?
<!-- /hints -->
