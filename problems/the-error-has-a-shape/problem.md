---
title: The Error Has a Shape
subject: ml
rating: 1000
tags: [regression, camera]
similar: [best-fit-by-hand, camera-projection]
skills: [error-analysis, least-squares]
assumes: [least-squares]
gist: "From the boxes around 400 people, predict how far away each person is, after finding out why the project's fit is more than five metres off."
composer: Opus 5.6
reviewer: Opus 5.6
---
A small delivery robot drives along the pavement. It has one camera, and a detector draws a box around every person in the picture. To pass somebody safely, the robot must know one more thing: how far away is this person?

![The same person twice. At twice the distance, the box is half as high.](figure:near_and_far)

The box itself tells you. The further away a person is, the smaller the box around them. So you can fit a model to boxes whose distance somebody has measured, and it gives you the distance for every new box.

You join this project when it is already running. The data are there, a model is fitted, and it is bad: on average, its distances are more than five metres off. Somebody has already tried a model with more inputs. That did not help.

It is tempting to go on like this, with a larger model, and then a still larger one. But look at the errors first. Do they come from chance alone? Then there is nothing more to learn from them. Or do they have something in common? Then this tells you what is wrong.

The goal of this problem is to bring the error from more than five metres to under 60 centimetres, by finding out what the errors have in common. Every model you will ever train makes errors, whether it finds objects, writes text or makes pictures, and this is how you find out why.

You need [least squares](concept:least-squares), as in *The Line Nobody Is On*. *Pinhole Camera Projection* shows why far things look small, but the one formula you need from there is on the page.

You do not write a `solve` function here. You download a file and work on your own computer, in Python with numpy, and with any plots you like (matplotlib, for example). Then you hand in what you found. The data do not come from a real robot: a script made them. They are the same in every attempt.
