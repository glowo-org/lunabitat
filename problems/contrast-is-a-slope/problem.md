---
title: Contrast Is a Slope
subject: calculus
rating: 800
tags: [calculus, intensity]
similar: [contrast-stretch, histogram-equalization, response-curve-fit]
skills: [derivative-as-slope]
gist: "Slopes of a tone curve by hand: from a lookup table, from its formula at one grey, the tangent as contrast and brightness, and the grey where the slope has a given value."
composer: Opus 5.6
reviewer: Opus 5.6
---
Many photo editors have a panel called *Curves*. The curve in it says, for each grey of the photo, which grey you get on the screen. It is called a **tone curve**. Bend it upwards, and the whole photo gets lighter.

![A photo before and after a tone curve. Orange: the greys of the planks (left) and of the sky with its clouds (right) in the photo. Purple: what the curve makes of them on the screen. The two orange bands are equally wide. The purple ones are not.](figure:door_and_sky)

Look at the door in the shade, and at the clouds. In the photo, the planks of the door differ from each other by the same small amount as the clouds differ from the sky. On the screen, the planks stand out, and the clouds are almost gone. The curve made every grey lighter. But greys that were close to each other did not stay equally close: it pulled some of them apart, and it pressed others together.

The goal of this problem is to say, for any grey of a photo, what a tone curve does to a small difference there: how far it pulls two close greys apart, or presses them together. One number says it: the **slope** of the curve at that grey.

Computer vision works with such small differences. An edge, a corner or a texture is a place where neighbouring pixels differ. Networks are often trained on photos whose tones were changed on purpose. Where the curve is too flat, an edge is almost gone for them too.

The question behind it is larger than photos: when the input changes a little, how much does the output change? Calculus starts with this question, and so does the training of every network.

This is the first problem of calculus, and school algebra is enough: fractions, and multiplying out brackets. You work with pencil and paper, a calculator helps, and you type numbers into a form. Every attempt gets another curve.

A grey is a number, and a larger number is a lighter grey. Each page says which numbers stand for black and white. Type a fraction as `7/3`. A decimal passes too, if it is right to four decimal places.
