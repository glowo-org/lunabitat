## Each number, times its chance

There are only {{ limit }} cases: {% if limit == 3 %}1, 2 or 3{% else %}1, 2, 3 or 4{% endif %} pictures. The shop makes picture {{ limit }} whenever the {% if limit == 3 %}two{% else %}three{% endif %} before it are bad, and then it stops, good or bad:

$$
\begin{array}{r|{% if limit == 3 %}ccc{% else %}cccc{% endif %}} \text{pictures} & {% if limit == 3 %}1 & 2 & 3{% else %}1 & 2 & 3 & 4{% endif %} \\ \hline \rule{0pt}{1.2em} \text{chance} & {{ show.products | join(' & ') }} \end{array}
$$

Out of very many customers, a share of {{ show.chances[0] }} gets one picture, a share of {{ show.chances[1] }} gets two, and so on. Multiply each number of pictures by the share of customers who get it, and add up. This is an **average with weights**: a number counts more when it comes more often. Here the weights are the chances:

$$
{{ show.sum }} = {{ show.average }}
$$

This average is called the **expectation**, or the expected value. For a number $N$ that chance decides, it is

$$
E[N] = \sum_n n \cdot P(N = n)
$$

You can check it without any formula. Let a program serve 100,000 customers:

```python
import random

def pictures():
    for n in range(1, {{ limit + 1 }}):
        if random.random() < {{ show.c }}:  # picture n is good
            return n
    return {{ limit }}

print(sum(pictures() for _ in range(100_000)) / 100_000)
```

It prints a number within 0.02 of your answer.

The slip is to give {{ limit }} pictures the chance {{ show.last_good }}, as if the last one had to be good. Then the chances add up to {{ show.without_sum }} and not to 1. Some customers are missing: those who had {{ limit }} bad pictures. The shop made these pictures too.

<!-- page -->

## What if there is no limit?

Let the limit grow. With a limit of 5, the average is {{ show.at[0] }}, with 10 it is {{ show.at[1] }}, and with 20 it is {{ show.at[2] }}, all rounded:

![The average for every limit from 1 to 20. Your limit is the dark point.](figure:growing_limit)

The points climb towards one number, and it is a simple one: ${{ '1/' ~ show.c }} {{ show.wait }}$. Why this one?

Without a limit, let the shop serve one customer after another, and put all the pictures in one long row. Each customer ends with a good picture, so cut the row after every good one:

![{{ of }} pictures of the row, {{ good }} of them good. Each piece belongs to one customer.](figure:cut_row)

Now think of a very long row. Of every {{ of }} pictures, {{ good }} are good, and each good one ends a piece. So there are {{ good }} pieces for every {{ of }} pictures. A piece has {{ of }}/{{ good }} pictures on average, which is $1/{{ show.c }}$.

This holds for any tries that are independent and all succeed with the same chance $p$: **on average, it takes $1/p$ tries until the first success.**

## Next

So far the shop could buy every picture alone. What does it pay when it cannot?
