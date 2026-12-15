## What the result shows

$$
M = BA = {{ show.M | tex }}
$$

The step that acts first stands next to the point: the pipeline sends $x$ to $B(Ax)$, and $B(Ax) = (BA)\,x$. {% if stated == "nested" -%}
The line `out = B @ (A @ x)` has that shape already, so the product is read off it as it stands. Told in words, the same pipeline is "first $A$, then $B$": the words name the two letters in the opposite order to the product.
{%- elif stated == "lines" -%}
The two lines name $A$ first, and the product writes it last. Lines of code follow each other in time, and a product of maps is read from right to left.
{%- else -%}
The words name $A$ first, and the product writes it last: a product of maps is read from right to left.
{%- endif %}

The other product, $AB$, is the pipeline that does $B$ first, and it is another matrix.

The corner of checkpoint 1 agrees with your $M$. $A$ sent $Q$ to $({{ show.Aq | join(', ') }})$, $B$ sends that point on to $\left({{ show.Mq | join(', ') }}\right)$, and $MQ$ is the same place reached in one step.

If this checkpoint cost you more than it should, the practice problem for it is *Order of Composition*.

## Next

The same two steps once more, for points kept the way code keeps them.
