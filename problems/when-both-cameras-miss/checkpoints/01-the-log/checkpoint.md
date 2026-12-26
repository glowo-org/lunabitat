---
title: The log
kind: answer
fields: [given, expected]
label_given: "Of the pedestrians that A missed, the share that B missed too: a number from 0 to 1"
label_expected: "The number of pedestrians that both would miss, if the misses were independent and each camera missed as many in total as in your log"
---
Somebody has watched the videos of one crossing and written down every pedestrian: did camera A see them, and did camera B? This is your log of {{ log.n }} pedestrians:

![Your log. Every pedestrian is counted in one of the four cells.](figure:your_log)

Read the first row like this: A saw all these pedestrians, but {{ one.only_b }} of them were missed by B.

Both cameras missed {{ log.both }} pedestrians. Is that many, or is it what you should expect from two cameras that miss this often? To answer, you need something to compare it with.

Sort the pedestrians into two groups: those that A saw, and those that A missed. The misses of B are called **independent** of the misses of A if knowing the group of a pedestrian tells you nothing about B. Then B misses the same share of both groups.

## What to submit

- Look only at the pedestrians that A missed. What share of them did B miss too? This is a number from 0 to 1.
- Now imagine the same {{ log.n }} pedestrians and two cameras whose misses are independent. One misses as many of them in total as A, the other as many as B. How many would both miss?

<!-- hints -->
Same share in both groups: what share of everybody?
<!-- /hints -->
