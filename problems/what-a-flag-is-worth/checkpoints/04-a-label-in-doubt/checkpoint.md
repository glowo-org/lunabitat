---
title: A label in doubt
kind: answer
fields: [labelled, trust, mislabelled]
label_labelled: "The share of all photos that are labelled “fox”"
label_trust: "The probability that a photo labelled “fox” shows a fox"
label_mislabelled: "The share of all photos whose label is wrong"
---
{% set s = photos.shares %}{% set t = photos.table -%}
This data set is for training a network to recognise animals. The photos were taken at night, in gardens, and each one shows one animal: {{ s[0] }}% show a cat, {{ s[1] }}% a dog, and only {{ s[2] }}% a fox.

People have written a label under every photo. They worked fast, and many photos are dark, so some labels are wrong. Later, experts looked at every photo again, and counted how often each animal got each label:

![Each row stands for the photos of one animal, and says which labels they got. Every row makes 100%.](figure:label_table)

Read the last number of the first row like this: {{ t[0][2] }}% of the photos that show a cat are labelled "fox".

## What to submit

- The share of all photos that are labelled "fox".
- The probability that a photo labelled "fox" shows a fox.
- The share of all photos whose label is wrong, whatever the label says.

Each is a number from 0 to 1, not a percent.

<!-- hints -->
Of 10,000 photos, how many show each animal?

<!-- hint -->
What share of all photos are cats with a wrong label?
<!-- /hints -->
