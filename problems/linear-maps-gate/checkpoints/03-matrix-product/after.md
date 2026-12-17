## What the result shows

$$
M = BA = {{ show.M | tex }}
$$

The step that acts first stands next to the point. The pipeline sends $x$ to $B(Ax)$, and $B(Ax) = (BA)\,x$. {% if stated == "nested" -%}
The line `out = B @ (A @ x)` already has this shape, so you can read the product straight off it. In words, the same pipeline is "first $A$, then $B$": the words name the two letters in the opposite order to the product.
{%- elif stated == "lines" -%}
The two lines name $A$ first, and the product writes it last. Lines of code run one after the other in time, and a product of maps is read from right to left.
{%- else -%}
The words name $A$ first, and the product writes it last: a product of maps is read from right to left.
{%- endif %}

![The patch through $A$, then through $B$. $M$ takes it to the same place in one step. Red, dashed: where $AB$, the other order, takes it.](figure:both_steps)

The other product, $AB$, is the pipeline that does $B$ first. It is another matrix, and it puts the patch in another place.

Follow the corner $Q$ of checkpoint 1 to check your $M$. $A$ sent $Q$ to $({{ show.Aq | join(', ') }})$, and $B$ sends that point on to $\left({{ show.Mq | join(', ') }}\right)$. $MQ$ is the same place, reached in one step.

If this checkpoint was harder than it should be, the practice problem for it is *Order of Composition*.

## Next

The same two steps once more, for points stored the way code stores them.
