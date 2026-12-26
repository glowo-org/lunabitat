---
title: One Token at a Time
subject: probability
rating: 800
tags: [probability, language-models]
similar: [color-histogram, confusion-matrix]
skills: [probability-of-events, conditional-probability]
gist: "Probabilities from the next-word table of a language model, by hand: an event that several words share, two events at once, the next word after a ban and after top-p sampling, and two words in a row."
composer: Opus 5.6
reviewer: Opus 5.6
---
Ask a language model for a sentence, and it writes one small piece at a time. Such a piece is called a **token**: a word, or a part of a word. In this problem every token is a whole word, so from here on we just say "word".

Before each word, the model reads the text so far and makes a table. For every word it knows, the table gives the chance that this word comes next. One word is drawn by these chances and joins the text. Then the model makes a new table, for the next place.

![A model writes three words. Each table shows only its three likeliest lines; the word that was drawn is green. It does not have to be the likeliest one.](figure:one_at_a_time)

So everything that a model may write is in its tables. But one line of a table answers only a small question: how likely is this one word? People ask larger ones. How likely is the model to name a colour, or to say something rude? And the program that draws the words often crosses out some lines first, because a word is forbidden, or too unlikely. What do the other lines tell you then?

The goal of this problem is to answer any question of this kind: for anything that the model may write, how likely is it, also after some of the lines have been crossed out? Much of the work on language models rests on this: how their words are drawn, how their answers are scored, and how training makes a good answer more likely.

This is the first problem on probability, and you need only fractions and percent. You work by hand and type numbers into a form. Every attempt gets other tables.

A **probability** is a number from 0 to 1. The tables show percent: 35% is the number 0.35. Type a fraction as `7/20`. A decimal passes too, if it is right to four decimal places.
