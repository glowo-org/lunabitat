---
title: A run of pulls
kind: answer
fields: [good]
label_good: "The probability that machine A is the better one, now that you have seen all {{ run | length }} pulls"
---
You stay at machine A. Together with the first pull, you have now pulled it {{ run | length }} times. In order: **{{ two.words }}**.

![All your pulls, the first one on the left. A full coin: the pull paid. An empty coin: it paid nothing.](figure:your_run)

The machines are the same two as before. The better one pays with probability {{ better }}, the worse one with probability {{ worse }}. The pulls do not influence each other: a machine does not remember what it did. Before your very first pull, the better one was equally likely to be A or B.

How sure can you be now that machine A is the better one?

## What to submit

The probability that machine A is the better one, now that you have seen all {{ run | length }} pulls. It is a number from 0 to 1.

<!-- hints -->
Can you take all your pulls as one single result?
<!-- /hints -->
