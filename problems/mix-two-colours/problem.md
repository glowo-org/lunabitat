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
Shine a red lamp and a blue lamp on a white wall and the wall turns purple. Turn one of them up and the purple shifts. Which colours can two lamps make between them, and are there colours they can never make, however you set them?

That is a question about **vectors**: lists of numbers that you stretch and add. A colour is one (how much red, green and blue), and so is a step across a map (how far east, how far north). Stretching and adding is all that linear algebra ever does to them, which makes this the place to start: it is the first problem of the linear-algebra track, and everything in it is done by hand.

You are handed a few small vectors and asked for numbers, which you type into a form; every attempt draws other numbers.

Pencil and paper are enough, and a sketch on squared paper helps.
