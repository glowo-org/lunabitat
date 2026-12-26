## The line keeps the slope of the start

The root is a power with something inside, so the slope of the curve needs the chain rule:

$$
x'(t) = {{ show.front }}{% if show.front in ("", "-") %}{% else %} \cdot {% endif %}\frac{1}{2\sqrt{t^2 + {{ s }}^2}} \cdot 2t = {{ show.front }}\frac{t}{\sqrt{t^2 + {{ s }}^2}}
$$

At $t = {{ t0 }}$ the root is {{ show.r0 }}. So the pixel has the grey value ${{ m }} {{ show.signed_r0 }} = {{ show.x0 }}$ there, and the slope is ${{ show.dot }}\frac{ {{- t0 -}} }{ {{- show.r0 -}} } = {{ show.slope }}$. From {{ t0 }} to {{ t1 }}, the noise level changes by $-{{ show.step }}$. The step lands at

$$
{{ show.x0 }} + {{ show.slope_par }} \cdot (-{{ show.step }}) = {{ show.line }}
$$

On the curve, the root is {{ show.r1 }} at $t = {{ t1 }}$, and the grey value is ${{ m }} {{ show.signed_r1 }} = {{ show.x1 }}$. So the miss is

$$
{{ show.x1 }} - {{ show.line }} = {{ show.miss }}
$$

![Left: your step. Right: its end, enlarged. Green: the miss.](figure:one_step)

{% if show.darker -%}
The step lands too dark. While the noise falls, the curve gets flatter: the pixel gets darker more and more slowly. But the sampler goes on with the slope that it had at the start, so it goes too far.
{%- else -%}
The step lands too light. While the noise falls, the curve gets flatter: the pixel gets lighter more and more slowly. But the sampler goes on with the slope that it had at the start, so it goes too far.
{%- endif %}

The curve is not made up. Suppose that the greys of clean pictures spread around {{ m }} like a bell curve (a Gaussian), with a standard deviation of {{ s }}. Then the path that a pixel should follow is exactly a curve like yours.

## The noise falls

The slip is to take the step as $+{{ show.step }}$, and to land at ${{ show.up }}$. {% if show.darker %}The slope is positive, so the grey value grows when $t$ grows. But here $t$ falls, and the grey value falls with it.{% else %}The slope is negative, so the grey value falls when $t$ grows. But here $t$ falls, and the grey value grows.{% endif %}

## Next

The line misses because the slope changes on the way. How fast does it change, and can the step make use of that?
