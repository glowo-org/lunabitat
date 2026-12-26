## What is left becomes the whole

![Above: your table as one strip, with empty frames for the words that top-p sampling crosses out. Below: the words that it keeps, stretched to the full length, in rounded numbers. The {{ kinds2 }} are blue.](figure:rescaled)

One of the words that are left must come next, so their chances must make 1 again. And they keep their proportions, so all of them grow by the same factor. To get there, divide each chance by the sum of the chances that are left.

With `{{ banned }}` forbidden, that is $1 - {{ cut.banned }} = {{ cut.left }}$:

$$
P(\text{ {{- asked -}} } \mid \text{not {{ banned }}}) = \frac{ {{- cut.asked -}} }{ {{- cut.left -}} } = {{ cut.ban }} \approx {{ cut.ban_dec }}
$$

Read the bar $\mid$ as "given". Top-p sampling keeps {{ cut.count }} words, with {{ cut.total }} together. Among them, {% if cut.of_kinds == 1 %}{{ cut.of_kind }} is the only {{ kind2 }}, with {{ cut.part }}{% else %}the {{ kinds2 }} are {{ cut.of_kind }}, with ${{ cut.part_sum }} = {{ cut.part }}${% endif %}:

$$
P(\text{ {{- kind2 -}} } \mid \text{kept}) = \frac{ {{- cut.part -}} }{ {{- cut.total -}} } = {{ cut.top }} \approx {{ cut.top_dec }}
$$

A probability like these two is called a **conditional probability**. Once you know that an event $A$ happens, only its lines are left, and you ask for $B$ in this smaller table:

$$
P(B \mid A) = \frac{P(A \text{ and } B)}{P(A)}
$$

Models that make a picture token by token do the same: their sampler crosses out unlikely tokens and scales up the rest.

## The step that is easy to forget

The slip is to stop at {{ cut.part }}. That is still a share of the whole table, where the words that were crossed out have their {{ cut.lost }}%. With such numbers, {{ cut.lost }} sentences out of 100 would get no next word at all.

## Next

That was one word. The next word gets a new table, and that table depends on the word before it.
