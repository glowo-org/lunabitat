---
title: "Bayes' rule: from the answer to the leak"
kind: answer
skills: [bayes-rule]
fields: [leaked_right, leaked_wrong]
label_leaked_right: "You see that B got the question right: the probability that this question has leaked"
label_leaked_wrong: "You see that B got the question wrong: the probability that this question has leaked"
---
Model B has taken the same test. {% if mode == "percent" %}As before, {{ leaked }}% of the questions have leaked.{% else %}As before, {{ leaked }} of the {{ n }} questions have leaked.{% endif %} The makers have worked out the two scores of B:

![The scores of model B. A clean question is one that has not leaked.](figure:scores_of_b)

You have the test and the answers of B in front of you. But nobody tells you which questions have leaked. You pick one question at random, and look at what B has answered.

## What to submit

- B got this question right. The probability that the question has leaked.
- B got this question wrong. The probability that the question has leaked.

Both are numbers from 0 to 1, not percents.
