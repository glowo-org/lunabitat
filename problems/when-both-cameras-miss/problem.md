---
title: When Both Cameras Miss
subject: probability
rating: 1200
tags: [probability, detection]
similar: [which-machine-pays, what-a-flag-is-worth, worlds-that-fit, confusion-matrix]
skills: [independence, conditional-probability]
assumes: [conditional-probability]
gist: "When the chances of two failures may be multiplied, by hand: the log of two cameras against what independent misses would give, the pedestrians that both miss in fog and in clear air, what one miss says about the weather and about the other camera, and three cameras against one camera with a heat sensor."
composer: Opus 5.6
reviewer: Opus 5.6
---
Two cameras watch the same crossing. When one of them sees a pedestrian, a light warns the cars. Each camera misses some of the pedestrians, and that is why there are two: when one misses somebody, the other may still see them. The warning fails only when **both** miss the same person.

How often does that happen? Say that each camera misses 10 of every 100 pedestrians. Perhaps you would multiply: 10% of 10% is 1%, so both would miss only 1 of 100. With a third camera, it would be 1 of 1,000. Then a few cheap cameras would make every crossing safe.

![100 pedestrians at each of two crossings. Orange: only camera A missed them. Blue: only camera B missed them. Purple: both missed them.](figure:two_crossings)

At both of these crossings, each camera misses 10 of 100 pedestrians. On the left, both miss 1 person, just as the product says. On the right, both miss 8. So the two rates alone do not tell you how often the warning fails. What else do you have to know? And why would two cameras miss the same people?

The goal of this problem is to find out when you may multiply the chances of two failures, and what makes two devices fail together when you may not.

You meet this question wherever one device has to catch what another one misses. A self-driving car has several sensors for this reason. And sometimes several networks look at the same photo and vote, so that one of them can correct another.

You need [conditional probability](concept:conditional-probability) from *One Token at a Time* and [Bayes' rule](concept:bayes-rule) from *What a Flag Is Worth*. You work by hand, a calculator helps, and you type numbers into a form. Every attempt gets other numbers.

A probability is a number from 0 to 1. Type a fraction as `3/20`. A decimal passes too, if it is right to four decimal places.
