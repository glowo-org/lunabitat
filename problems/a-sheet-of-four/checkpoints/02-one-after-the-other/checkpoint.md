---
title: One after the other
kind: answer
fields: [first]
label_first: "Each picture is good with chance {{ show.c }}, whatever came before it: the probability that picture {{ n }} is the first good one"
---
For the next customer, the generator makes only one picture. The shop looks at it. If it is bad, the generator makes another one, and so on. The shop stops at the first good picture.

![Nobody has seen these pictures yet. Will the shop stop at picture {{ n }}?](figure:one_by_one)

One try is again one picture, from the same generator. It is good with chance {{ show.c }}, whatever came before it.

## What to submit

The probability that picture {{ n }} is the first good one.

It is a number from 0 to 1, not a percent.
