---
title: The next word
kind: answer
fields: [either, neither, both]
label_either: "“The robot picked up the …”: the probability that the next word is {{ a_kind }}, or starts with `{{ letter }}`, or both"
label_neither: "The same table: the probability that the next word is not {{ a_kind }} and does not start with `{{ letter }}`"
label_both: "“{{ lost.text }} …”, the lost table: the probability that the next word is {{ a_kind }} and starts with `{{ letter }}`"
---
The model has written "The robot picked up the", and one more word must come. This is its table:

![Your table. Each line is a word that may come next, with its kind and its chance. Every other word has chance 0.](figure:your_table)

Let the model write this next word 100 times: `{{ table[0].word }}` comes about {{ table[0].pct }} times. Each time exactly one word comes next, so the chances of all the lines together make 100%.

Most questions are about more than one word. Here are two things that may happen:

- the next word is {{ a_kind }};
- the next word starts with `{{ letter }}`.

Something like this, which either happens or does not, is called an **event**. Its probability is the chance that it happens. Two events can happen together: a word can be {{ a_kind }} and also start with `{{ letter }}`.

## A lost table

The model has also written "{{ lost.text }}". The table for the word after that is lost, and only three probabilities were written down:

- the next word is {{ a_kind }}: {{ lost.A }}%;
- the next word starts with `{{ letter }}`: {{ lost.B }}%;
- at least one of the two happens: {{ lost.either }}%.

## What to submit

- For your table: the probability that the next word is {{ a_kind }}, or starts with `{{ letter }}`, or both.
- For your table: the probability that the next word is not {{ a_kind }} and does not start with `{{ letter }}`.
- For the lost table: the probability that both happen, so that the next word is {{ a_kind }} that starts with `{{ letter }}`.

Each is a number from 0 to 1, not a percent.

<!-- hints -->
For the lost table, picture two overlapping circles.

<!-- hint -->
"At least one of the two happens": which part of the picture?
<!-- /hints -->
