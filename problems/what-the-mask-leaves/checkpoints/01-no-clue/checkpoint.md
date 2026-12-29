---
title: No clue
kind: answer
fields: [no_clue]
label_no_clue: "Texts of {{ words }} words. Each word is hidden with chance {{ show.c }}, independently of the others: how many hidden words of a text have no clue (green in the example: no word right beside them can be seen), on average over very many texts"
figure_no_clue: no_clue
---
Read `a cup ____ tea`. You know the hidden word at once, because the words beside it tell you. So let us call a word that can be seen, right before or right after a hidden word, a **clue** for it.

The hard ones are the hidden words without a clue:

![An example with 9 words. Green: the 2 hidden words without a clue. The other 4 hidden words (blue) have one.](figure:no_clue)

The first and the last word of a text have only one word beside them.

## Your program

Every text of your program has {{ words }} words. For each word it draws a new random number, and this number alone decides whether the word is hidden. That happens with chance {{ show.c }}. So the words are hidden independently of each other.

## What to submit

How many hidden words without a clue a text has, on average over very many texts.

Do not round it to a whole number.

<!-- hints -->
How often is word 6 green?

<!-- hint -->
In 1000 texts, how many first words are green? Second words?
<!-- /hints -->
