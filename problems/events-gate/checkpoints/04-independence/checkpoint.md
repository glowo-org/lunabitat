---
title: "Independence: two models, one test"
kind: answer
skills: [independence]
fields: [both, second]
label_both: "One question of the test, picked at random: the probability that both models get it right"
label_second: "You see that A got the question right: the probability that B got it right too"
---
Now put the answers of both models side by side. {% if mode == "percent" %}As before, {{ leaked }}% of the questions have leaked.{% else %}As before, {{ leaked }} of the {{ n }} questions have leaked.{% endif %} These are the scores, with those of A from checkpoint 2:

![The scores of both models.](figure:scores_of_both)

On this test you may take the following as given. Among the leaked questions, the answers of A and B are **independent**. Among the clean questions, they are independent too.

## What to submit

Pick one question of the test at random.

- The probability that both models get it right.
- You see that A got it right. The probability that B got it right too.

Both are numbers from 0 to 1, not percents.
