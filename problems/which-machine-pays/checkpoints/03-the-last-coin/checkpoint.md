---
title: The last coin
kind: answer
fields: [tried, other]
label_tried: "The probability that machine A pays, if you put your last coin into it"
label_other: "The probability that machine B pays, if you put your last coin into it"
---
You have one coin left. So far you have pulled machine A {{ run | length }} times, and machine B never. Which machine should get your last coin?

![Your pulls so far. A full coin: the pull paid. An empty coin: it paid nothing.](figure:your_run)

The machines are the same two as before. The better one pays with probability {{ better }} on every pull, the worse one with probability {{ worse }}, and the pulls do not influence each other.

You have already worked out what your run says about machine A:

$$
P(\text{A is better} \mid \text{your run}) = {{ two.good }} {{ two.good_value }}
$$

Now you want to know how likely a win is at each machine.

## What to submit

- You put your last coin into machine A. The probability that it pays.
- You put it into machine B instead. The probability that it pays.

Each is a number from 0 to 1.

<!-- hints -->
How many better machines are there?

<!-- hint -->
How likely is it now that B is better?
<!-- /hints -->
