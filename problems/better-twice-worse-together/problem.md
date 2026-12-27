---
title: Better Twice, Worse Together
subject: probability
rating: 900
tags: [probability, metrics]
similar: [what-a-flag-is-worth, events-gate, confusion-matrix]
skills: [conditional-expectation]
gist: "Two programs that read scanned pages, by hand: a table of test results on which a report names the worse program, the mix of pages at which the report sees no difference, and the share of an office's pages that each program will get right."
composer: Opus 5.6
reviewer: Opus 5.6
---
An office has shelves full of paper, and it wants to search all of it on a computer. So it scans every page, and a program turns each scan into text. Some of the pages are printed, the others are written by hand.

Two teams have each built such a program, **A** and **B**. Each team has tested its own program, on printed and handwritten pages that it has picked itself. A page counts as **right** when the program has read it without a mistake.

Which program should the office take? A short **report** answers this. It puts all the pages of a test together, and finds the share of them that the program got right: its **overall share**. Then it names the program with the larger one.

![Left: the two kinds of pages. Right: a report, which names the program with the larger overall share.](figure:one_number)

This looks fair, and models are often chosen like this: one number for each, and the larger number wins. But such a number can name the worse program, even when every page was counted correctly.

The goal of this problem is to show how an overall share can name the worse of two programs, and then to make a comparison that cannot go wrong in this way. You need it whenever you keep one of two models because its number is larger. If the number names the wrong one, you keep the worse model, and nothing tells you.

Shares and fractions are all you need. You work by hand, a calculator helps, and you type numbers into boxes. Every attempt gets other numbers.

A share is a number from 0 to 1: 35% is the share 0.35. Type a fraction as `7/16`. A decimal passes too, if it is right to four decimal places.
