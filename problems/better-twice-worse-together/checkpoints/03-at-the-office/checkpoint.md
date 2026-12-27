---
title: At the office
kind: answer
fields: [fair]
label_fair: "The share of all pages of a usual day ({{ office[0] }} printed, {{ office[1] }} handwritten) that each program will get right"
figure_fair: the_report
label_fair_rows: [A, B]
---
The same two programs again. Now both tests are done, and the report names B:

![The two tests, and what the report says about them.](figure:the_report)

But the office scans other pages. On a usual day, {{ office[0] }} of them are printed and {{ office[1] }} are handwritten. A program keeps its two shares here too.

## What to submit

For each program, the share of all the pages of such a day that it will get right. Both are numbers from 0 to 1, not percents.
