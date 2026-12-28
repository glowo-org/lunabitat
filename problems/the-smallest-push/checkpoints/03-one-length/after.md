## {% if show.stop %}Straight against the gradient{% else %}Along the gradient{% endif %}

By the slopes, a push changes the score by its dot product with the gradient. A dot product is the two lengths times the cosine of the angle $\theta$ between the two arrows:

$$
\text{change of } z = \lVert \nabla z \rVert \cdot {{ show.L }} \cdot \cos\theta, \qquad \lVert \nabla z \rVert = \sqrt{ {{- show.squares -}} } = {{ show.size }}
$$

Both lengths are fixed, so you can only choose the angle. {% if show.stop -%}
The score falls most when $\cos\theta = -1$: the push points straight against the gradient. So turn the gradient round, and give it the length ${{ show.L }}$:
{%- else -%}
The score rises most when $\cos\theta = 1$: the push points the same way as the gradient. So keep its direction, and give it the length ${{ show.L }}$:
{%- endif %}

$$
\Delta a = {{ show.push_f[0] }} {{ show.push[0] }} \qquad\qquad \Delta b = {{ show.push_f[1] }} {{ show.push[1] }}
$$

![Your push (green) and the direction of the gradient (purple). At a right angle to them, the score stays (dashed). The hollow point changes only the {{ show.steeper }} pixel.](figure:best_push)

So the arrow of the slopes tells you three things at once. The score climbs fastest along it, falls fastest against it, and stays the same at a right angle to it.

## Not the {{ show.steeper }} pixel alone

The slip is to use the whole length on the pixel that matters more. That moves the score by ${{ show.L }} \cdot {{ show.steep }} = {{ show.alone }}$. Your push moves it by ${{ show.L }} \cdot {{ show.size }} = {{ show.moves }}$. Look at the circle near the hollow point: go a little way along it towards your push, and the {{ show.steeper }} pixel loses almost nothing, while the other one already helps.

## Next

To change what the network says, the score has to {% if show.stop %}fall from ${{ show.z0 }}$ to 0{% else %}rise from ${{ show.z0 }}$ to 0{% endif %}. By the slopes, even the best push needs the length $\frac{ {{- show.z -}} }{ {{- show.size -}} } {{ show.need }}$ for that. The {{ show.steeper }} pixel would get {% if show.darker %}darker{% else %}lighter{% endif %} by {% if show.about %}about {% endif %}${{ show.large }}$. Its grey is ${{ show.grey }}$, and a grey must stay between 0 and 1. So your photo has no room for this push.

But the other 1022 pixels are still frozen. Now all of them may change, each one only so little that nobody sees it.
