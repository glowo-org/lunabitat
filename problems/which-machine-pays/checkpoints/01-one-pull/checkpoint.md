---
title: One pull
kind: answer
fields: [good, again]
label_good: "The probability that machine A is the better one, now that its first pull has paid"
label_again: "The probability that the next pull of machine A pays too"
---
Two machines stand side by side, machine A and machine B. One of them is better:

- the better machine pays with probability {{ better }} on every pull;
- the worse machine pays with probability {{ worse }} on every pull.

You know these two numbers, but not which machine is which. Before the first pull, the better one is equally likely to be A or B.

The pulls do not influence each other. A machine does not remember what it did: even right after a win, the better one pays with probability {{ better }}.

You put a coin into machine A and pull. It pays.

![Your two machines. The full coin: your only pull so far, and it paid.](figure:one_pull)

Perhaps you have found the better machine. Perhaps you have pulled the worse one, and you were lucky. How sure can you be?

## What to submit

- The probability that machine A is the better one, now that you have seen this win.
- You pull machine A once more. The probability that it pays again.

Each is a number from 0 to 1.

<!-- hints -->
Picture 200 players: for half, A is better.

<!-- hint -->
Only the winners pull again: how many of them win?
<!-- /hints -->
