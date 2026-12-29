## One try is one sheet

What does the shop do again and again? It buys a sheet. So now one try is a whole sheet, and it succeeds if at least one of its pictures is good. It fails only if all four are bad:

$$
P(\text{a sheet succeeds}) = 1 - {{ show.q }}^4 {{ show.some_is }}
$$

The sheets are independent, and all of them succeed with this chance. So the shop needs $1/(1 - {{ show.q }}^4) \approx {{ show.sheets }}$ sheets on average, and it pays

$$
\frac{ {{- price -}} }{1 - {{ show.q }}^4} {{ show.cost_is }} \text{ cents}
$$

## Not four tries of one picture

The slip is to go on counting pictures: a good one takes $1/{{ show.c }}$ pictures on average, and a picture costs a quarter of a sheet, {{ show.single }} cents. That gives

$$
\frac{ {{- show.single -}} }{ {{- show.c -}} } {{ show.singles }} \text{ cents}
$$

This would be the price if the shop could buy the pictures one by one and stop at the first good one.

![An example, bought in both ways. Green: the first good picture. Orange: the pictures after it on the same sheet, which the shop also paid for.](figure:sheets_and_singles)

On a sheet, the shop also pays for the pictures after the first good one. So whole sheets cost it more than single pictures at a quarter of the price would.

## Two questions before you calculate

You have used one generator with one chance, and still every step had its own answer. **Before you calculate, say what one try is, and what you count**: how many of a fixed number of tries succeed, or how many tries it takes until the first success.

## Next

The problem to practise next is *Better Twice, Worse Together*. There, each of two programs is judged by one number, and the larger number can belong to the worse program.
