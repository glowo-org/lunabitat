---
title: Four at once
kind: answer
fields: [sheet]
label_sheet: "Each picture is good with chance {{ show.c }}, whatever the others are: the probability that exactly {{ k }} of the 4 pictures on a sheet {% if k == 1 %}is{% else %}are{% endif %} good"
---
The shop asks for a poster that says {{ word }}, and the generator makes four pictures at once. The shop calls them a **sheet**:

![A sheet from another day. It has {{ [0, 2, 3, 1][k] }} good picture{% if k != 3 %}s{% endif %}.](figure:a_sheet)

One **try** is one picture. The shop has looked at very many of them. With every word, {{ good }} of every {{ of }} were good. So each picture is good with chance {{ show.c }}.

The generator starts each picture from new random numbers. So the tries are independent: whether one picture is good tells you nothing about the others.

## What to submit

The probability that on the next sheet exactly {{ k }} of the four pictures {% if k == 1 %}is{% else %}are{% endif %} good, not more and not fewer.

It is a number from 0 to 1, not a percent.

<!-- hints -->
Draw two different sheets that both fit the question.

<!-- hint -->
To miss no sheet: number the places 1 to 4.
<!-- /hints -->
