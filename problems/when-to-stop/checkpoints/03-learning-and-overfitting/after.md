## What one more epoch brings, and what it costs

Take the slopes of the two parts. The exponential is its own slope, and the chain rule multiplies it by the slope of the exponent, $-\frac{1}{ {{- tau -}} }$:

$$
L'(t) = -\frac{ {{- show.a -}} }{ {{- tau -}} }\,e^{-t/{{ tau }}} + {{ show.b }}
$$

The first term is what learning brings: the loss falls by this much per epoch. The second term is what overfitting costs. At the best moment, the two cancel:

$$
\frac{ {{- show.a -}} }{ {{- tau -}} }\,e^{-t/{{ tau }}} = {{ show.b }} \quad\Longrightarrow\quad e^{-t/{{ tau }}} = \frac{1}{ {{- show.R -}} }
$$

Turn both sides upside down. Then the logarithm brings the exponent down:

$$
e^{t/{{ tau }}} = {{ show.R }} \quad\Longrightarrow\quad t = {{ tau }} \ln {{ show.R }} \approx {{ show.t }}
$$

At this moment, the loss is

$$
{{ show.a }} \cdot \frac{1}{ {{- show.R -}} } + {{ show.b }} \cdot {{ show.t }} \approx {{ show.L }}
$$

![Your two parts and their sum, the validation loss (blue). At the best moment, one part falls as fast as the other one climbs, so the sum is flat.](figure:slopes_cancel)

Learning brings less and less, and overfitting always costs the same. So before this moment the loss falls, and after it the loss climbs. There is only one turn. So once a run has passed this moment, neither its start nor its end can be lower.

## Not where the parts are equal

The slip is to look for the place where the two parts cross, here at about $t = {{ show.cross }}$. There the parts are equally large. But stopping or going on is a question about the next epoch: how much does it bring, and how much does it cost? At the crossing, learning still brings about ${{ show.brings }}$ per epoch, and overfitting costs only ${{ show.b }}$.

## Next

Here, what one more epoch brings and what it costs were two parts of a sum. In the last step they are in one product.
