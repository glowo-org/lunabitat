## The same view, two answers

What you saw is this: he opens the third machine, and it is empty. Ask for each possibility how likely that was:

$$
\begin{array}{l|ccc} \text{the prize is in the} & \text{first} & \text{second} & \text{third} \\ \hline \text{he knows} & 0.5 & 1 & 0 \\ \text{he does not know} & 0.5 & 0.5 & 0 \end{array}
$$

The last column is 0 for both: if the prize were in the third machine, the third would not be empty. Only one number is different. If the prize is in the second machine, the attendant who knows has no choice: he must open the third. The other one tosses his coin.

![All evenings. Above a column: where the prize is. In it: the machine he opens. Coloured: that machine is the third, and it is empty.](figure:both_attendants)

$$
\begin{aligned} \text{he knows:} \quad & \frac{ {{- three.first }} \cdot 0.5}{ {{- three.first }} \cdot 0.5 + {{ three.second }} \cdot 1} = {{ three.knows }} {{ three.knows_value }} \\[10pt] \text{he does not know:} \quad & \frac{ {{- three.first }} \cdot 0.5}{ {{- three.first }} \cdot 0.5 + {{ three.second }} \cdot 0.5} = {{ three.blind }} {{ three.blind_value }} \end{aligned}
$$

{% if mode == "down" -%}
Before he came, the probability was {{ three.first }}. The attendant who knows has lowered it, the other one has raised it. And both showed you the same thing.
{%- else -%}
Before he came, the probability was {{ three.first }}. Both have raised it, the one who does not know more than the other. And both showed you the same thing.
{%- endif %}

## Who chose what you see?

So ask two things about whatever you see. How likely was it under each possibility? And who chose to show it to you?

The slip is to forget the second question and answer ${{ three.blind }}$ twice: cross out the third machine, and scale up the other two. That is right for the attendant who does not know: his choice has nothing to do with the prize.

With the attendant who knows, this is the old puzzle of the three doors, the Monty Hall problem. There all three are equally likely, and the probability of your own door stays 1/3. Here it moves, because the second and the third machine are not equally likely.

The authors of an image generator also choose which pictures you see. When they write "uncurated" below them, they tell you their rule: nobody has picked the best ones.

## The computer agrees

```python
import random

def first_has_it(knows):
    kept = []
    for _ in range(100_000):
        prize = random.choices([1, 2, 3], [{{ prize | join(", ") }}])[0]
        opened = random.choice([m for m in (2, 3) if not (knows and m == prize)])
        if opened == 3 and prize != 3:  # this evening fits what you saw
            kept.append(prize == 1)
    return sum(kept) / len(kept)

print(first_has_it(True), first_has_it(False))
```

It prints two numbers close to {{ three.knows_dec }} and {{ three.blind_dec }}. The two attendants differ in a single condition, `not (knows and m == prize)`.

## Next

The pulls of a machine did not influence each other, and still one win made the next win more likely. So when may you multiply two probabilities, and when not? Practise this next in *When Both Cameras Miss*.
