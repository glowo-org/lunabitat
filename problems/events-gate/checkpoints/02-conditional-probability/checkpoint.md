---
title: "Conditional probability: one test, two scores"
kind: answer
skills: [conditional-probability]
fields: [on_leaked, clean]
label_on_leaked: "The score of model A on the leaked questions: of the leaked questions, the share that A gets right"
label_clean: "The score of model A on the clean questions: of the clean questions, the share that A gets right"
---
Model A has taken the test. {% if mode == "percent" -%}
It gets {{ right }}% of all questions right. As before, {{ leaked }}% of all questions have leaked. And for {{ right_leaked }}% of all questions both are true: they have leaked, and A gets them right.
{%- else -%}
It gets {{ right }} of the {{ n }} questions right. As before, {{ leaked }} of the {{ n }} questions have leaked. And for {{ right_leaked }} of the {{ n }} questions both are true: they have leaked, and A gets them right.
{%- endif %}

![The three numbers of model A, below the whole test.](figure:three_numbers)

The makers of the test do not trust this one score. They want two scores: how well A does on the leaked questions, and how well it does on the **clean** ones, those that have not leaked.

## What to submit

- The score of A on the leaked questions: of the leaked questions, the share that A gets right.
- The score of A on the clean questions: of the clean questions, the share that A gets right.

Both are numbers from 0 to 1, not percents.
