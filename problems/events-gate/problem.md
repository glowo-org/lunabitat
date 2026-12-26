---
title: The Test That Leaked
subject: probability
rating: 1200
tags: [probability, language-models]
similar: [one-token-at-a-time, what-a-flag-is-worth, which-machine-pays, when-both-cameras-miss]
skills: [probability-of-events, conditional-probability, bayes-rule, independence]
gist: "Gate of the block on events and conditional probability, by hand on one test for language models, some of whose questions were in the training texts: the questions that are neither leaked nor hard and the pairs with at least one leak, the two scores behind the one score of a model, how likely a leak is after a right and after a wrong answer, and how often two models are right together."
composer: Opus 5.6
reviewer: Opus 5.6
---
A **test** for language models is a list of questions whose answers are known. The share of the questions that a model gets right is its **score**, and people compare models by their scores.

A language model is trained on a huge number of texts, and many of them come from the web. But many tests are on the web too, with their answers. So some questions of a test may be in the texts that the model was trained on. We say that such a question has **leaked**: the model may have seen its answer before. If the model gets it right, did it find the answer, or did it only remember it?

![The second question of this test has leaked: it is also in the training texts on the left.](figure:leak)

This problem is the **gate** of the block *Events and conditional probability*, the first block of the probability track. Its goal is to show whether you can say, without help, what the scores on such a test are worth. So its checkpoints come without explanations. If you know conditional probability already, skip the practice problems of the block and start here.

An attempt gives you one test and two models, A and B. Both were trained on the same texts, so a question that has leaked has leaked for both of them. A question that has not leaked is called **clean**. Every attempt gets other numbers.

When your answer does not pass, the checkpoint names the skill to work on. Do the practice problem for that skill, then come back for a new test.

You work by hand, and a calculator helps. Every answer is a number from 0 to 1, not a percent. Type a fraction as `4/7`. A decimal passes too, if it is right to four decimal places.
