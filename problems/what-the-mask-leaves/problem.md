---
title: What the Mask Leaves
subject: probability
rating: 1000
tags: [probability, language-models]
similar: [a-sheet-of-four, better-twice-worse-together, one-token-at-a-time]
skills: [expectation, conditional-expectation]
after_ac: [expectation]
gist: "How hard a text with hidden words is to fill in, by hand: the average number of hidden words with no seen word beside them, the average number of gaps, and the average number of gaps when some texts have more of their words hidden than others."
composer: Opus 5.6
reviewer: Opus 5.6
---
Some language models learn to write by filling in. A program takes a text and hides some of its words, and the model has to say what they are.

Here are two texts for such a model. Try to fill them in yourself:

![Each text has 12 words, and 4 of them are hidden (blue).](figure:two_texts)

The first one is easy. In the second one, nobody can know what the brother did. And yet the same number of words is hidden. So it matters how many words are hidden, but also where they stand.

Nobody chooses where. People only set how likely each word is to be hidden, and the rest is random. The pattern of hidden words that comes out is called the **mask** of the text. The same text can get an easy mask or a hard one.

The goal of this problem is to say how hard a text will be to fill in, on average, before a single word is hidden.

People need this when they decide how much to hide, in texts or in pictures. If it is too little, the model learns little. If it is too much, the model can only guess.

You need the [product of two probabilities](concept:conditional-probability), and you should know from *When Both Cameras Miss* what **independent** means. From *A Sheet of Four* you need the average over very many tries, and from *Better Twice, Worse Together* the average with weights. You work by hand, a calculator helps, and you type numbers into a form. Every attempt gets another program.

A **probability**, or chance, is a number from 0 to 1. You may type the calculation in place of its result, such as `3*0.5^2`, or a fraction such as `3/8`. A decimal passes too, if it is right to four decimal places.
