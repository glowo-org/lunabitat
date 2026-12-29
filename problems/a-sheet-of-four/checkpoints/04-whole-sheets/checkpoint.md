---
title: Only whole sheets
kind: answer
fields: [cost]
label_cost: "The shop buys whole sheets of 4 pictures for {{ price }} cents each, until a sheet has at least one good picture. Each picture is good with chance {{ show.c }}, whatever the others are: what the shop pays for one customer on average, in cents"
---
The generator belongs to a company, and the company changes its prices. It does not sell single pictures any more. It sells sheets of four, and each sheet costs {{ price }} cents:

![A sheet that nobody has seen yet.](figure:a_priced_sheet)

The shop buys a sheet and looks at it. If no picture on it is good, it buys another sheet, and so on. It stops as soon as a sheet has at least one good picture. There is no limit now.

The generator is still the same. Each picture is good with chance {{ show.c }}, whatever the others are, on the same sheet and on other sheets.

## What to submit

What the shop pays for one customer, on average over very many customers, in cents.

Do not round it to whole cents. A decimal must be right to four decimal places, or type the calculation.

<!-- hints -->
What is one try now?

<!-- hint -->
"At least one good picture": what is the opposite?
<!-- /hints -->
