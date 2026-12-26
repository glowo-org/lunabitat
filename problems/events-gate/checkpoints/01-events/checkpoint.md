---
title: "Events: leaked questions and hard ones"
kind: answer
skills: [probability-of-events]
fields: [neither, some]
label_neither: "One question of the test, picked at random: the probability that it has not leaked and is not hard"
label_some: "The same question and its follow-up: the probability that at least one of the two has leaked"
---
The makers of the test have looked for every question in the training texts. They have also marked the questions that they find hard. This is what they know:

{% if mode == "percent" -%}
- {{ leaked }}% of the questions have leaked.
- {{ hard }}% of the questions are hard.
- {{ hard_leaked }}% of the questions are both: they have leaked, and they are hard.
{%- else -%}
- The test has {{ n }} questions.
- {{ leaked }} of them have leaked.
- {{ hard }} of them are hard.
- {{ hard_leaked }} of them are both: they have leaked, and they are hard.
{%- endif %}

Every question also has a **follow-up**, a second question about the same thing. It is not counted as a question of the test, but it can leak too:

![An example of a question and its follow-up, and what the makers have found out about the follow-ups of this test.](figure:question_and_follow_up)

Read the first number like this: take only the questions that have leaked. For {{ after_leaked }}% of them, the follow-up has leaked too.

## What to submit

Pick one question of the test at random: every question is equally likely.

- The probability that this question has not leaked and is not hard.
- The probability that at least one of the two has leaked: this question, or its follow-up, or both.

Both are numbers from 0 to 1, not percents.
