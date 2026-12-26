---
title: Which Machine Pays?
subject: probability
rating: 1200
tags: [probability, reinforcement-learning]
similar: [what-a-flag-is-worth, when-both-cameras-miss, worlds-that-fit, one-token-at-a-time]
skills: [bayes-rule, conditional-probability]
assumes: [bayes-rule, conditional-probability]
gist: "How sure a player may be about machines that look alike, by hand: after one pull that paid, after a run of pulls, for the next pull of each machine, and after an attendant has opened an empty one, with and without knowing where the prize is."
composer: Opus 5.6
reviewer: Opus 5.6
---
An arcade has machines with a lever. You put in a coin and pull the lever, and the machine pays or it does not. The machines look alike, but some of them pay more often than others.

![What one player has seen so far. A full coin is a pull that paid. An empty coin is a pull that paid nothing. Which machine would you pull next?](figure:which_next)

Nobody tells you which machine is the best one. You can only pull and watch. But a bad machine also pays now and then, and a good one often pays nothing. So what does one win tell you? What do three losses after it tell you?

And sometimes you do not choose what you see. The arcade has an attendant, who looks after the machines. He opens one of them and lets you look inside, and perhaps he knows more than you do. What does that tell you?

The goal of this problem is to turn everything you have seen into how sure you can be about each machine, also when somebody else chose what you got to see.

Reinforcement learning is about players like this one. An agent tries something, sees whether it is rewarded, and must decide what to try next. The simplest task of this kind is even named after these machines. It is called a **multi-armed bandit**. "One-armed bandit" is an old name for a machine with one lever: the lever is its arm, and it takes your money.

You need [conditional probability](concept:conditional-probability) from *One Token at a Time* and [Bayes' rule](concept:bayes-rule) from *What a Flag Is Worth*. You work by hand, a calculator helps, and you type numbers into a form. Every attempt gets other numbers.

A probability is a number from 0 to 1. Type a fraction as `3/20`. A decimal passes too, if it is right to four decimal places.
