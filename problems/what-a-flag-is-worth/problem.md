---
title: What a Flag Is Worth
subject: probability
rating: 1000
tags: [probability, classification]
similar: [one-token-at-a-time, confusion-matrix, average-precision]
skills: [bayes-rule]
gist: "From a sign to its cause, by hand: how many flags of a filter for generated pictures are right, on two sites; how many mistakes the filter may make at most for a given share of right flags; and how far a rare label of a data set can be trusted."
composer: Opus 5.6
reviewer: Opus 5.6
---
Image generators make pictures that look like photos. A site where people share photos wants to know which uploads are real. So do people who collect photos to train a new model. For this there are programs that look at a picture and guess. Here such a program is called a **filter**: when it thinks that a picture is generated, it puts a **flag** on it.

Every filter makes mistakes, so the people who build one test it. Say they give it generated pictures, and 87 of every 100 get a flag. Now you have a picture with a flag in front of you. How likely is it that this picture is generated?

The test started from a generated picture and asked for the flag. You start from the flag and ask about the picture.

It is the same whenever you see a **sign** and not its **cause**. The alarm of a detector is a sign. So is a label in a data set: under a photo it says "fox", but the person who wrote it may have been wrong. Networks learn from such labels, and people act on such alarms.

![Two signs, each with its cause. Gray: what somebody has counted. Green: what you want to know.](figure:two_directions)

The goal of this problem is to say how far you can believe a sign. A test tells you how often the sign shows when its cause is there. You go the other way, and find out how likely the cause is when the sign shows.

You need [conditional probability](concept:conditional-probability) and the product along a path, both from *One Token at a Time*. You work by hand, a calculator helps, and you type numbers into a form. Every attempt gets other numbers.

A probability is a number from 0 to 1: 7% is the number 0.07. Type a fraction as `3/8`. A decimal passes too, if it is right to four decimal places. Type large numbers without a comma: `1250`.
