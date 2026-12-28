---
title: Gaps
kind: answer
fields: [gaps]
label_gaps: "Texts of {{ words }} words. Each word is hidden with chance {{ show.c }}, independently of the others: how many gaps a text has (hidden words in a row are one gap, and a single one is a gap too), on average over very many texts"
figure_gaps: numbered_gaps
---
Hidden words in a row make one **gap**:

![The example from before, with 6 hidden words in 3 gaps.](figure:numbered_gaps)

A single hidden word is a gap too. A gap may also stand at the beginning or at the end of the text. And if all the words are hidden, the whole text is one gap.

If the same number of hidden words lies in fewer gaps, the gaps are longer, and the text is usually harder to fill in.

Your program is the same as before. Its texts have {{ words }} words, and it hides each word with chance {{ show.c }}, independently of the others.

## What to submit

How many gaps a text has, on average over very many texts.

Do not round it to a whole number.

<!-- hints -->
Which one word of each gap would you count?

<!-- hint -->
When does word 6 count? And the first word of the text? And the last?
<!-- /hints -->
