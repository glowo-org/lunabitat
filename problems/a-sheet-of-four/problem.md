---
title: A Sheet of Four
subject: probability
rating: 900
tags: [probability, generative-models]
similar: [one-token-at-a-time, better-twice-worse-together, when-both-cameras-miss]
skills: [discrete-distributions, expectation]
gist: "How many pictures an image generator needs until it spells a word correctly, by hand: the probability of a given number of good pictures on a sheet of four, the probability that a given picture is the first good one, the average number of pictures with a limit, and the average cost when only whole sheets are sold."
composer: Opus 5.6
reviewer: Opus 5.6
---
A shop sells posters with one word on them: SUMMER for a balcony, COFFEE for a kitchen. The pictures come from an **image generator**, a program that turns a sentence into a picture.

Some generators draw well and spell badly. So the shop looks at every picture before it prints it. A picture is **good** if its word is spelled correctly. If not, it is **bad**, and the generator has to make another one.

![Two customers want the same poster. For the first one, the first picture was good. For the second one, only the fifth was.](figure:two_customers)

Both customers asked for the same word, and the same generator made their pictures. One was lucky, and the other was not. But every picture costs money, and the shop has to name its price before it knows who will be lucky.

The goal of this problem is to say how many pictures one has to make until a good one is among them, and what that costs.

The question comes back with every generative model. An image generator and a language model both draw their answers by chance, so people often make several and keep a good one. How many are enough, and are they worth their price?

You need the [product along a path](concept:conditional-probability) from *One Token at a Time*, and you should know from *When Both Cameras Miss* what **independent** means. You work by hand, a calculator helps, and you type numbers into a form. Every attempt gets another generator.

A **probability**, or chance, is a number from 0 to 1. You may type the calculation in place of its result, such as `3*0.5^2`, or a fraction such as `3/8`. A decimal passes too, if it is right to four decimal places.
