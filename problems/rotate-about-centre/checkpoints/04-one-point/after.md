## Read the product from the right

{% if chain.stated4 == "code" -%}
In `M @ X`, which is `{{ chain.last4 }} @ {{ chain.first4 }} @ X`, the factor next to the point is ${{ chain.first4 }}$.
{%- else -%}
In $MX = {{ chain.last4 }}{{ chain.first4 }}X$, the factor next to the point is ${{ chain.first4 }}$.
{%- endif %} So ${{ chain.first4 }}$ acts first, although it is written last. It turns the point, then shifts it:

$$
R_{{ chain.first4 }}\,X + t_{{ chain.first4 }} = {{ chain.show.turned_X | tex }} + {{ chain.show.t_first4 | tex }} = {{ chain.show.mid4 | tex }}
$$

That is the place in between. ${{ chain.last4 }}$ takes it from there:

$$
R_{{ chain.last4 }} {{ chain.show.mid4 | tex }} + t_{{ chain.last4 }} = {{ chain.show.turned_mid | tex }} + {{ chain.show.t_last4 | tex }} = {{ chain.show.end4 | tex }}
$$

You did not need the product ${{ chain.last4 }}{{ chain.first4 }}$ for this: $({{ chain.last4 }}{{ chain.first4 }})X = {{ chain.last4 }}({{ chain.first4 }}X)$. You may put the brackets where the work is least, but you may not change the order of the factors.

Read from the left, the product would send the point through ${{ chain.last4 }}$ first. That is the chain of checkpoint 3, and it ends at $({{ chain.show.end3 | join(", ") }})$.

![$X$ (hollow) through your chain (solid arrows) and through the chain of checkpoint 3 (dashed): both the stop in between and the end differ.](figure:chains)

## In vision

A camera's pose is often kept as the rigid motion from the world to the camera. When the camera moves, visual odometry multiplies the new motion onto the **left** of the pose, because it acts last. Multiply it onto the right, and the path of the camera is wrong from the next frame on.

Before you multiply two maps, ask which of them the point meets first, and put that one next to the point.
