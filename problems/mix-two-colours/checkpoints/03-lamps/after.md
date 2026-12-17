## The colours two lamps can make

![Lamp U at power {{ la | num }}, lamp V at power {{ lb | num }}, and the wall. In each channel, the wall's bar is the two lamps' bars added.](figure:the_mix)

You chose two readings of the wall, and the third one came with them: $t = {{ t | num }}$ in {{ ch_t }}. You had no choice there. Two powers give you two free numbers, and the camera reads three.

Ask for the same {{ ch_1 }} and {{ ch_2 }} with one more unit of {{ ch_t }}:

$$
w' = {{ w_off | tex }}
$$

The {{ ch_1 }} and {{ ch_2 }} equations have not changed, so they give $a = {{ la | num }}$ and $b = {{ lb | num }}$ again. Those powers make {{ t | num }} in {{ ch_t }}, not {{ (t + 1) | num }}. No choice of powers makes $w'$: it is not in the span of $u$ and $v$.

In checkpoint 2, two arrows in the plane reached every point. Here the vectors have three entries, and two of them reach much less. Every combination $a\,u + b\,v$ lies on one flat sheet: the **plane through the origin that holds $u$ and $v$**. The origin is the dark wall, with both lamps off. That plane is the span.

![Colour space, with your {{ ch_1 }} and {{ ch_2 }} readings on the floor and {{ ch_t }} upwards. The light piece is part of the plane of $u$ and $v$; the darker wedge between them holds the powers you can set, up to a little more than yours. The dashed line holds every colour with your {{ ch_1 }} and {{ ch_2 }} readings, and the plane crosses it only at $w$. Every other colour on that line, $w'$ too, is off the plane.](figure:colour_plane)

{% if lamps_alike %}Your two lamps are almost the same colour, so $u$ and $v$ point almost the same way, and the wedge between them is very thin. The plane still holds both of them.

{% endif %}Colour space has three dimensions, and a plane is thin in it: almost every colour lies off the plane. A third lamp, with a colour off the plane, makes the span all of colour space. That is why a screen has three kinds of subpixel, not two.

Two remarks on the powers.

- **They do not add up to 1.** Yours add up to {{ (la + lb) | num }}. "Mixing" makes you think of shares of a whole, like two paints that fill one pot. A linear combination has no such rule. When the coefficients do add up to 1 and neither is negative, the mix is a **blend**, and it lies on the straight segment from $u$ to $v$: a small part of the plane.
- **A lamp cannot have negative power.** So two real lamps only make the wedge of the plane between the directions of $u$ and $v$; that is the darker wedge in the figure. The span is the whole plane, with negative coefficients too, as in checkpoint 1.

<!-- page -->

## Where vision meets this

"Which combination of these few known vectors is the vector I measured?" Two classic problems ask this for every pixel.

**Alpha matting.** Look at the edge of a strand of hair in a photo. One pixel there sees partly hair and partly the wall behind it. Say the hair has the colour $F$, the wall the colour $B$, and the hair covers the share $\alpha$ of the pixel. Then the camera reads the blend

$$
C = \alpha F + (1 - \alpha) B
$$

![The blends of a wall colour $B$ and a hair colour $F$, for $\alpha$ from 0 to 1.](figure:matting)

To cut a person out of a photo and paste them onto another background, you find $\alpha$ for every pixel. With $F$ and $B$ known, this is checkpoint 3 with coefficients that do add up to 1. $C$ must lie on the segment from $B$ to $F$, and the three channels give three equations for the one unknown $\alpha$.

**Stain unmixing.** A tissue slide in a hospital lab is dyed with two stains, usually haematoxylin (blue-purple, in the cell nuclei) and eosin (pink, in most of the rest). Each stain absorbs light with a colour signature of its own. Take the negative logarithm of the share of light that gets through (the **optical density**), and the absorptions add up:

$$
d = a\,h + b\,e
$$

Here $d$ is the pixel, $h$ and $e$ are the signatures of the two stains, and $a$ and $b$ say how much of each stain is at that spot. Solve for them at every pixel, and one photo becomes two images, one per stain. This is **colour deconvolution**: checkpoint 3, once per pixel.

In both problems, the measured colour is never exactly on the plane or on the segment: there is noise, and the model is a little wrong. Your $t$ was the one reading that made three equations in two unknowns agree. When they do not agree, you ask which point of the span is *nearest* to the measurement. That needs lengths and angles, which the dot product brings next, and it leads to least squares.
