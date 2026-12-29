## Only one path leads there

If picture {{ n }} is the first good one, then all pictures before it are bad. So there is only one path, and you multiply along it:

$$
{{ show.path }} = {{ show.first }}
$$

This time no number stands in front. The good picture can stand in one place only, at the end.

![Each column is as high as the share of customers who need this picture. Green: the share for whom it is the first good one.](figure:still_waiting)

Follow the columns from left to right. Every customer needs picture 1. Of the customers who need a picture, a share of {{ show.q }} gets a bad one and needs the next. So each column is {{ show.q }} times as high as the one before. The green parts shrink in the same way.

One try is still one picture. But now you count something else: **how many tries it takes until the first one succeeds**. The green chances are called a **geometric distribution**. If each try succeeds with chance $p$,

$$
P(\text{the first success is try } n) = (1 - p)^{n - 1}\, p
$$

## Not the chance of one picture

The slip is to answer {{ show.c }}, because every picture is good with this chance. That is true for a customer who needs picture {{ n }}. But only a share of {{ show.need }} of all customers ever needs it.

## Next

The columns get lower and lower, but they never end. A few customers need very many pictures, and the shop does not want to pay for all of them.
