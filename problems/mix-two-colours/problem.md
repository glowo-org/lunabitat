---
title: Mixing Two Colours
subject: linalg
rating: 800
tags: [linear-algebra, color]
similar: [rgb-to-gray, kmeans-colors]
skills: [linear-combination]
gist: "Linear combinations of two vectors by hand: compute one, find the two coefficients of a 2D target, then the powers of two coloured lamps that give two RGB channels and the third channel they force."
composer: Fable 5.2
reviewer: Opus 5.5
---

Shine a red lamp and a blue lamp on a white wall, and the wall turns purple. Turn the red lamp up, and the purple moves towards red. Which colours can two lamps make together? And are there colours they can never make, however you set them?

![A red lamp, a blue lamp, and the wall with both lamps on. Each swatch is a colour, and the bars are its three numbers. Look at the bars: the wall's numbers are the two lamps' numbers added.](figure:two_lamps)

A camera pixel measures three numbers: how much red, green and blue light it sees. A list of numbers like this is a **vector**. A step across a map is a vector too: how far east, how far north. You do two things with vectors: you stretch them, and you add them. Almost everything in linear algebra is built from these two moves, so this is where it starts.

This is the first problem of the linear-algebra track, and you do everything by hand. You type a few numbers into a form, and every attempt gets new numbers. The pages draw the pictures for you; for the rest, pencil and squared paper are enough.
