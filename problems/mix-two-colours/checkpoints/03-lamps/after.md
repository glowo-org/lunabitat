## The colours two lamps can make

You chose two readings of the wall, and the third one came with them: $t = {{ t | num }}$ in {{ ch_t }}. You had no choice there. Two powers give you two free numbers, and the camera reads three.

Ask for the same {{ ch_1 }} and {{ ch_2 }} with one more unit of {{ ch_t }}:

$$
w' = {{ w_off | tex }}
$$

The {{ ch_1 }} and {{ ch_2 }} equations have not changed, so they give $a = {{ la | num }}$ and $b = {{ lb | num }}$ again. Those powers make {{ t | num }} in {{ ch_t }}, not {{ (t + 1) | num }}. No choice of powers makes $w'$.

In the plane, two arrows reached every point. Here every combination $a\,u + b\,v$ lies on one flat sheet: the **plane through the origin that holds $u$ and $v$**. That plane is their span, and the origin is the dark wall, with both lamps off.

![Colour space, with {{ ch_t }} upwards. The dashed line holds every colour with your {{ ch_1 }} and {{ ch_2 }} readings, $w'$ too, and it meets the plane of $u$ and $v$ only at $w$. No power is negative, so the lamps reach only the part of the plane between $u$ and $v$ (darker).{% if lamps_alike %} Your lamps are almost the same colour, so that part is very thin.{% endif %}](figure:colour_plane)

Almost every colour lies off that plane, and two lamps can never make it. A third lamp, with a colour off the plane, makes the span all of colour space. That is why a screen has three kinds of subpixel, not two.
