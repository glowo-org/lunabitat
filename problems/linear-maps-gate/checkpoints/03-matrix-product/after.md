## The step that acts first stands next to the point

$$
M = BA = {{ show.M | tex }}
$$

The pipeline sends a point $x$ to $B(Ax)$, and $B(Ax) = (BA)\,x$. So $A$, which acts first, stands on the right, next to the point.

![Your patch through $A$, then through $B$. $M$ takes it to the same place in one step.{% if order_shows %} Red, dashed: where $AB$ takes it.{% endif %}](figure:both_steps)

Follow the corner $Q$ of checkpoint 1. $A$ sends it to $({{ show.Aq | join(', ') }})$, and $B$ sends that point on to $\left({{ show.Mq | join(', ') }}\right)$. That is $MQ$.

{% if stated == "nested" -%}
The line `out = B @ (A @ x)` already has the two letters in the right order. The slip here is to swap them because $A$ acts first.
{%- elif stated == "lines" -%}
The slip here is to write the two letters in the order of the two lines of code, $A$ first.
{%- else -%}
The slip here is to write the two letters in the order in which the words name them, $A$ first.
{%- endif %} That gives $AB$, the pipeline that does $B$ first.

If this checkpoint was harder than it should be, the practice problem for it is *Order of Composition*.

## Next

The same two steps once more, for points stored the way code stores them.
