---
title: Two kinds of masks
kind: answer
fields: [all_texts]
label_all_texts: "Texts of {{ words }} words. A share of {{ show.w }} of them gets a light mask (each word is hidden with chance {{ show.light }}), the others a heavy mask (chance {{ show.heavy }}). Within a text, the words are hidden independently: how many gaps a text has (hidden words in a row are one gap, and a single one is a gap too), on average over all texts"
figure_all_texts: two_kinds
---
When such a model answers a question, it starts with an answer in which every word is hidden, and fills it in step by step. So it has to practise on texts with many hidden words, and on texts with few.

For this, the program now draws a chance for each text, before it hides any of its words. A real program can draw any number between 0 and 1. To keep it simple, yours knows only two kinds of masks, a **light** one and a **heavy** one:

![One text of each kind, as an example. Blue: hidden words.](figure:two_kinds)

- A share of {{ show.w }} of all texts gets a light mask. In these texts, each word is hidden with chance {{ show.light }}{% if chance < 50 %}, as before{% endif %}.
- The others, a share of {{ show.v }}, get a heavy mask. In these texts, each word is hidden with chance {{ show.heavy }}{% if chance > 50 %}, as before{% endif %}.

The texts still have {{ words }} words. Once a text has its chance, its words are hidden independently of each other. Gaps are counted as before.

## What to submit

How many gaps a text has, on average over very many texts of both kinds together.

Do not round it to a whole number.

<!-- hints -->
In 1000 texts, how many gaps come from light masks?
<!-- /hints -->
