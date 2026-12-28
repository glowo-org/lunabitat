## One sheet, and all sheets like it

Take one sheet with exactly {{ k }} good picture{% if k != 1 %}s{% endif %}: {% if k == 1 %}the first picture is good, and the other three are bad{% elif k == 2 %}the first two pictures are good, and the other two are bad{% else %}the first three pictures are good, and the last one is bad{% endif %}. The tries are independent, so you multiply along the path:

$$
{{ show.along }} = {{ show.one }}
$$

But the {% if k == 3 %}bad picture{% elif k == 2 %}good pictures{% else %}good picture{% endif %} may also stand in {% if k == 2 %}other places{% else %}another place{% endif %}:

![All 16 sheets that can come, sorted by the number of good pictures (green). Below: the chance of each column, rounded.](figure:sixteen)

In your column there are {{ show.ways }} sheets. All of them have the same chance, because each chance is a product of the same four factors, only in another order. So the chances of {{ show.ways }} equal cases add up to

$$
{{ show.ways }} \cdot {{ show.short }} = {{ show.sheet }}
$$

One try was one picture, and a try succeeds if the picture is good. The number of tries was fixed, and you counted **how many of them succeed**. The chances of the five columns are called a **binomial distribution**. For $n$ independent tries that each succeed with chance $p$, it is

$$
P(k \text{ succeed}) = \binom{n}{k}\, p^k\, (1 - p)^{n - k}
$$

Here $\binom{n}{k}$ is the number of ways to choose the $k$ tries that succeed. Python counts them for you: `math.comb(4, {{ k }})` is {{ show.ways }}.

## The number in front

The slip is to stop at {{ show.one }}. This is the chance of one single sheet, with each good and each bad picture in a fixed place. But you were asked how many are good, and not where they stand.

## Next

Four pictures at once can be too many, or too few. What if the shop makes one, looks at it, and then decides?
