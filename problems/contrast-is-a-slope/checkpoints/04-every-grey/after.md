## Keep the grey as a letter too

To find a grey from its slope, you need the slope at every grey. So leave $x$ as a letter, like $h$. Multiplied out, your curve is

$$
f(x) = {{ show.poly }}
$$

One step further, $x^2$ becomes $(x + h)^2 = x^2 + 2xh + h^2$. So the change on the screen is

$$
f(x + h) - f(x) = {{ show.change }}
$$

Divide by $h$, and let the step shrink:

$$
\frac{f(x + h) - f(x)}{h} = {{ show.whole }} {{ show.minus_a }}h \qquad \text{so} \qquad f'(x) = {{ show.whole }}
$$

The derivative is itself a function: a grey goes in, and the slope there comes out. Set it equal to ${{ k }}$:

$$
{{ show.whole }} = {{ k }} \quad\Longrightarrow\quad x = {{ show.xk_tex }}
$$

![Top: the slope of your curve at every grey, and the grey where it is ${{ k }}$ (green). Bottom: the same small difference at five greys, in the photo and on the screen.](figure:slope_everywhere)

{% if mode == "lighter" -%}
Your curve pulls dark greys apart and presses light greys together, like the one in the opening, which showed the planks and lost the clouds.
{%- else -%}
Your curve does the opposite of the one in the opening: it presses dark greys together and pulls light greys apart. It would make the clouds clearer and the planks harder to see.
{%- endif %} Only at the middle grey, where the slope is 1, do small differences stay as they are.

## A slope is not a grey

The slip is to solve $f(x) = {{ k }}$. That asks which grey becomes ${{ k }}$ on the screen{% if k > 1 %}, and no grey is lighter than white, which is 1{% endif %}. The slope says what becomes of a difference.

## Next

So a derivative is an exchange rate. A small change of the input, times the slope, is the change of the output. Training a network uses it for every weight: the derivative says how much the error changes when that weight changes a little.

Here you found every slope with a step that shrinks. For a longer formula that is a lot of work, and there are rules that do it for you. *What One Pixel Costs* is the problem to practise next: it takes a long formula apart into pieces whose slopes are easy.
