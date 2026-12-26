## An exchange rate

From {{ v[1] }} to {{ v[3] }}, the photo goes up by {{ show.run }}, and the screen goes up by {{ show.rise }}:

$$
\text{slope} = \frac{\text{change on the screen}}{\text{change in the photo}} = \frac{ {{ T[3] }} - {{ T[1] }} }{ {{ v[3] }} - {{ v[1] }} } = \frac{ {{ show.rise }} }{ {{ show.run }} } = {{ show.slope_tex }}
$$

![Left: the change in the photo (orange) and on the screen (purple). Right: your two spots, {{ d }} apart in the photo and {{ show.out }} apart on the screen.](figure:run_and_rise)

Read the slope as an exchange rate. A small change in the photo, times the slope, is the change on the screen:

$$
{{ d }} \cdot {{ show.slope_tex }} = {{ show.out }}
$$

In the other direction you divide. For a difference of {{ D }} on the screen, the photo needs

$$
{{ D }} \div {{ show.slope_tex }} = {{ show.din }}
$$

{% if show.pulls -%}
Your slope is above 1, so near {{ v[2] }} the curve pulls neighbouring greys apart. A slope below 1 would press them together.
{%- else -%}
Your slope is below 1, so near {{ v[2] }} the curve presses neighbouring greys together. A slope above 1 would pull them apart.
{%- endif %}

## Not the greys, but their changes

The slip is to divide the greys themselves: $\frac{ {{ T[2] }} }{ {{ v[2] }} } \approx {{ show.gain }}$. That number compares the grey {{ v[2] }} with what becomes of it. It says nothing about a neighbour. Think of a curve that adds 30 to every grey: the whole photo gets lighter, and no difference changes. Its slope is 1.

## Next

Look at the four steps of your table on the screen: {{ show.steps }}. They get {{ show.trend }} and {{ show.trend }}, so the slope is not the same everywhere, and yours is an average over {{ show.run }} greys. What is it at one grey? For that you need to look closer than a table can.
