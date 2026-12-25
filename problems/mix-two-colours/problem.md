---
title: Mixing Two Colours
subject: linalg
rating: 800
tags: [linear-algebra, color]
similar: [rgb-to-gray, kmeans-colors]
skills: [linear-combinations]
gist: "Linear combinations of two vectors by hand: compute one, find the two coefficients of a 2D target, then the powers of two coloured lamps that give two RGB channels and the third channel they force."
composer: Fable 5.2
reviewer: Opus 5.5
---

Shine a red lamp and a blue lamp on a white wall, and the wall turns purple. Turn the red lamp up, and the purple moves towards red. Which colours can two lamps make together? And are there colours they can never make?

![A red lamp, a blue lamp, and the wall with both on. Each bar is one number. The wall's numbers are those of the two lamps, added.](figure:two_lamps)

A camera pixel measures how much red, green and blue light it sees. Such a list of numbers is a **vector**. Turn a lamp up, and all its numbers grow by the same factor: you stretch its vector. Turn on a second lamp, and you add its vector.

The goal of this problem is to know what two vectors can make when you stretch and add them, and what they can never make. A pixel at the edge of an object sees two colours at once, the object's and the background's, so what it reads is such a mix. Almost all of linear algebra is built from these two moves, so the linear-algebra track starts here.

You need no linear algebra yet, only two equations with two unknowns, as at school. You work by hand, on squared paper, and type numbers into a form; every attempt gets new ones.
