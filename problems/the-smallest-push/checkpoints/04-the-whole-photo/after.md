## Every pixel goes to its limit

By the slopes, what one pixel does takes nothing away from the others. So each pixel changes by the whole $\varepsilon$, in the direction that makes the score {% if show.stop %}fall{% else %}rise{% endif %}. {% if show.stop -%}
Where the slope is positive, it gets darker. Where it is negative, it gets lighter.
{%- else -%}
Where the slope is positive, it gets lighter. Where it is negative, it gets darker.
{%- endif %} With the slope 0, it does not matter. The sign of a slope only decides the direction. The sizes of the slopes add up:

$$
{{ show.pulls }} = {{ show.total }}
$$

So the score {% if show.stop %}falls{% else %}rises{% endif %} by ${{ show.total }}\,\varepsilon$, and it has to {% if show.stop %}fall{% else %}rise{% endif %} by ${{ show.z }}$:

$$
\varepsilon = {{ show.e }}
$$

A screen has 255 steps from black to white, and your $\varepsilon$ is only {{ show.steps }} of them. The best push of only two pixels would change one of them by {% if show.about %}about {% endif %}${{ show.large }}$. The difference is that now {{ show.count }} pixels help, each with a very small part.

![Three photos of the same sign. No pixel of the second and the third differs from yours by more than $\varepsilon$. The scores are by the slopes.](figure:three_photos)

In the second photo, a coin decided for every pixel whether it gets lighter or darker by $\varepsilon$. Then the effects go both ways, and little is left of them: in 19 of 20 such photos, the score moves by less than {{ show.coin }}. So it is not the size of the change that fools the network, but its direction.

Goodfellow, Shlens and Szegedy showed this in 2014 with a photo of a panda. They changed every value by only one of these 255 steps, each in the direction that its slope told them, and the network was almost sure that it saw a gibbon.

## Sizes, not signs

The slip is to add the slopes with their signs, which gives ${{ show.signed }}$. That is right only if all pixels get lighter together. Then they work against each other.

So the gradient answers two questions: what a small change does, and which small change does the most. Practise this next in *Which Way Is Down*, where you read the same arrow off a picture.
