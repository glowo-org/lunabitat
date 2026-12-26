## Two parts of one slope

![Three curves through your score at $w = {{ w0 }}$. Orange: only the top changes. Purple: only the length changes. Blue: the score itself.](figure:two_parts)

At $w = {{ w0 }}$ the top is $T = {{ two.sum }} = {{ two.top }}$, and the length is $r = {{ two.length }}$.

**Only the top.** It changes by $x_1$ for each 1 of $w$, and it is divided by a length that stands still:

$$
\frac{x_1}{r} = \frac{ {{- x1 -}} }{ {{- two.length -}} } = {{ two.one }}
$$

**Only the length.** One over the length is a power with something inside, $(w^2 + m^2)^{-1/2}$. The power gives $-\frac{1}{2}(w^2 + m^2)^{-3/2}$, which is $-\frac{1}{2r^3}$. The inside gives $2w$. Multiply them, and the top $T$ stands in front:

$$
T \cdot \left(-\frac{1}{2r^3}\right) \cdot 2w = -\frac{T\,w}{r^3} = -\frac{ {{- two.top_par }} \cdot {{ two.w_par -}} }{ {{- two.length -}} ^3} = {{ two.two }}
$$

Both happen at the same time, so the slope of the score is the sum, ${{ two.whole }}$. {% if two.kind == "part" -%}
The two have opposite signs: the length takes back a part of what the top does.
{%- elif two.kind == "more" -%}
The two have opposite signs, and here the length takes back even more than the top does.
{%- else -%}
Here both have the same sign, so the length adds to what the top does.
{%- endif %}

The slip here is to forget the inside of the root. Without its slope $2w$, the second part comes out as $-\frac{T}{2r^3}{{ two.slip }}$.

If this checkpoint was harder than it should be, the practice problem for it is *What One Pixel Costs*.

## Next

One weight in a simpler score, and a probability that is not yet what it should be.
