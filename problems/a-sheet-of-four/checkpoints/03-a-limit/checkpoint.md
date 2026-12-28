---
title: With a limit
kind: answer
fields: [average]
label_average: "The shop stops at the first good picture, and never makes more than {{ limit }}. Each picture is good with chance {{ show.c }}, whatever came before it: the average number of pictures made for one customer"
---
Now the shop sets a limit. It still stops at the first good picture. But it never makes more than {{ limit }} pictures for one customer. If all of them are bad, that customer gets no poster.

These are the first six customers under the new rule:

![Green: a good picture. Gray: a bad one.](figure:six_customers)

The shop has made {{ show.six }} pictures for 6 customers. That is an average of {{ show.six }}/6 for one customer. With another six customers it would be another number. But with more and more customers, the average changes less and less, and it settles on one number.

One try is one picture, from the same generator as before. It is good with chance {{ show.c }}, whatever came before it.

## What to submit

The number on which this average settles: how many pictures the shop makes for one customer, on average over very many customers.

Do not round it to a whole number.

<!-- hints -->
How often does the shop make just 1 picture? Just 2?

<!-- hint -->
Do all these chances add up to 1?
<!-- /hints -->
