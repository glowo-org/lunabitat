---
title: Fool the report
kind: answer
fields: [T]
label_T: "Your table: A has the larger share on printed and on handwritten pages, and still the report names B. Every *seen* is from 20 to 200."
label_T_rows: ["A, printed", "A, handwritten", "B, printed", "B, handwritten"]
label_T_columns: [right, seen]
label_T_accepted: "any table that keeps the rules of the brief; it is judged as a whole"
---
Make up the results of both tests yourself, so that the report names the worse program. They are eight counts:

![Your table, still empty. For each program, the report puts both kinds of pages together.](figure:empty_table)

Each team has picked its own pages.

**Seen** is how many pages of this kind the program was tested on, and **right** is how many of them it got right. For example, `45` and `60` in one row mean: the program has seen 60 pages of this kind, and it got 45 of them right. That is a share of $45/60 = 0.75$.

Take such a share as exact: the program gets 75% of the pages of this kind right, in every test and in every office.

The report does not look at the two kinds. For each program it adds first, and then divides:

$$
\text{overall share} = \frac{\text{right on printed} + \text{right on handwritten}}{\text{seen printed} + \text{seen handwritten}}
$$

In your table, **A must be the better program**: for any page that the office scans, of either kind, A is more likely to get it right. And still **the report must name B**.

## What to submit

The eight counts, in the rows and columns of the table above. Your table passes when all three of these are true:

- On printed pages, the share of A is larger than the share of B.
- On handwritten pages, the share of A is larger than the share of B.
- The overall share of B is larger than the overall share of A.

Equal is not larger. Many tables pass, and you need only one. If the three sentences are not all true, the result names the first one that is not.

A test needs enough pages, and its counts must make sense. So a table is refused, and the result says why,

- when one of the four numbers under *seen* is below 20 or above 200;
- when a program has more pages right than it has seen;
- when a count is negative, or not a whole number.

<!-- hints -->
Can one team pick a harder test than the other?

<!-- hint -->
By how much could B on easy pages beat A on hard ones?
<!-- /hints -->
