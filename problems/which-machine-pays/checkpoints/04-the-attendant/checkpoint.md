---
title: The attendant
kind: answer
fields: [knows, blind]
label_knows: "The attendant knows where the prize is: the probability that it is in the first machine"
label_blind: "The attendant does not know where the prize is: the probability that it is in the first machine"
---
In the next room stand three other machines that look alike. Every evening, a prize lies in one of them, and the other two are empty. It is in the first machine on {{ prize[0] }}% of the evenings, in the second on {{ prize[1] }}%, and in the third on {{ prize[2] }}%.

You may open one machine. You choose the first. But before you open it, an attendant opens one of the other two for you. It is the third, and it is empty.

![What you see: the third machine is open. Below each machine: how often it has the prize.](figure:third_is_open)

Two attendants work here, on different evenings. Both always open one of the two machines that the player has not chosen. But they choose it in different ways:

- **One knows where the prize is.** He never opens the machine with the prize. If the prize is in yours, he may open either of the other two, and he tosses a fair coin to decide.
- **One does not know where the prize is.** He always tosses a fair coin. So he can open the machine with the prize by accident, but this evening he did not.

You see the same with both of them: the third machine is open, and it is empty.

## What to submit

- The probability that the prize is in the first machine, if the attendant knows where it is.
- The same probability, if the attendant does not know.

Each is a number from 0 to 1.

<!-- hints -->
Imagine the evening from each attendant's side.

<!-- hint -->
What if the prize is in the second machine?
<!-- /hints -->

## Check with a program, if you like

You can check your two numbers before you submit them. In about ten lines of Python, play 100,000 evenings: put the prize into a machine, let the attendant follow his rule, and throw away every evening that does not fit what you saw. The program only comes close, to about two decimal places. Submit the numbers that you worked out by hand.
