---
title: Crossed out
kind: answer
fields: [ban, top]
label_ban: "With `{{ banned }}` forbidden, and no other word crossed out: the probability that the next word is `{{ asked }}`"
label_top: "With top-p sampling at 80%, and no word forbidden: the probability that the next word is {{ a_kind2 }}"
---
Between the table and the text stands a small program, the **sampler**. It draws the next word. Before it draws, it may cross out some lines.

A word that is crossed out cannot come. The words that are left keep their proportions: if one was twice as likely as another before, it still is.

The sentence is again "The robot picked up the", with the same table:

![Your table, from the likeliest word down to the least likely one.](figure:your_table)

## A forbidden word

Somebody has told the sampler never to write `{{ banned }}`. It crosses out this one line, and draws from the others.

## The unlikely words

A real table has a line for every word the model knows, often more than 100,000. Most of them do not fit at all. Each one is very unlikely, but together they would spoil a sentence now and then. So the sampler starts at the likeliest word and goes down the table. It keeps each word, and stops as soon as the words it has kept have 80% or more together. All the others are crossed out. This is called **top-p sampling**, here with $p = 80\%$.

For example, in a table with 50%, 25%, 15% and 10% it keeps three words: the first two have only 75% together. No two words in your table have the same chance, so the order is clear.

## What to submit

- With `{{ banned }}` forbidden, and nothing else crossed out: the probability that the next word is `{{ asked }}`.
- With top-p sampling at 80%, and `{{ banned }}` allowed again: the probability that the next word is {{ a_kind2 }}.

Each is a number from 0 to 1, not a percent.

<!-- hints -->
Picture the table as 100 tickets to draw from.

<!-- hint -->
How many tickets can still be drawn?
<!-- /hints -->
