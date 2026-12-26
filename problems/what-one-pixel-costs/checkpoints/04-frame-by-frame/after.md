## Only the top, only the bottom

The shared area is $I = {{ show.a }} \cdot {{ show.b }} = {{ show.shared }}$. The two boxes have the area {{ show.whole }} each, so they cover $U = 2 \cdot {{ show.whole }} - I = {{ show.both }}$. What $I$ loses, $U$ gains: from checkpoint 2 you know $I' = -{{ show.loss }}$, so $U' = {{ show.loss }}$.

The IoU is the product $100 \cdot I \cdot U^{-1}$, so $I$ and $U$ change in turn. When only $I$ changes, the slope is

$$
100 \cdot \frac{I'}{U} = -\frac{100 \cdot {{ show.loss }} }{ {{- show.both -}} } {{ show.top }}
$$

When only $U$ changes, you need the slope of $U^{-1}$. The power gives $-U^{-2}$, and the chain multiplies it by $U'$:

$$
-100 \cdot \frac{I\,U'}{U^2} = -\frac{100 \cdot {{ show.shared }} \cdot {{ show.loss }} }{ {{- show.both -}} ^2} {{ show.bottom }}
$$

Together, the slope is {% if show.exact_sum %}{% else %}about {% endif %}$-{{ show.sum }}$ points per frame. For any fraction, this is the **quotient rule**:

$$
\left(\frac{I}{U}\right)' = \frac{I'}{U} - \frac{I\,U'}{U^2}
$$

Books often write it over one bottom, $\frac{I'U - I\,U'}{U^2}$. That is the same rule.

The slip is to divide the two slopes, $\frac{I'}{U'}$. Here that is $-1$ for every box, as long as the two touch, so it cannot be right.

![The IoU over your slide, and its slope at $t = {{ t }}$. From {% if show.exact_last %}frame {{ show.last }}{% else %}about frame {{ show.last }}{% endif %} on, the two boxes share nothing.](figure:iou_over_time)

At the end the IoU is 0 and stays 0, so its slope is 0 too. A network that learns from the IoU alone cannot find out there which way to move its box. That is one reason why many detectors are trained with the centre distance as well.

## Next

So far you knew the box. What does the first pixel cost on a small box, and what on a large one?
