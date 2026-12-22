## The step that acts first stands on the right

{% set one = two.show.pipe1 %}{% set other = two.show.pipe2 -%}
Follow your keypoint $K = ({{ two.K | join(", ") }})$ through pipeline 1. The {{ one.first_word }} comes first and takes it to ${{ one.first_name }}K = ({{ one.step | join(", ") }})$. Then the {{ one.last_word }} takes that to ${{ one.last_name }}({{ one.first_name }}K) = ({{ one.end | join(", ") }})$. By the rule $A(Bx) = (AB)x$, this is $({{ one.last_name }}{{ one.first_name }})K$, and the same holds for every point:

$$
M_1 = {{ one.product }} = {{ one.left | tex }} {{ one.right | tex }} = {{ one.M | tex }}
$$

![Pipeline 1, step by step (dashed: before the step). At the end, the blue and orange arrows are the columns of $M_1$.](figure:pipeline_1)

Pipeline 2 does the {{ other.first_word }} first, so its matrix is the other product, and $K$ ends at $({{ other.end | join(", ") }})$:

$$
M_2 = {{ other.product }} = {{ other.left | tex }} {{ other.right | tex }} = {{ other.M | tex }}
$$

![Pipeline 2, in the same frame.](figure:pipeline_2)

So a product names its steps **from right to left**: the first step on the right, the last on the left. The vector stands on the right, and the matrix next to it is the one that reaches it first. The common slip is to write the factors in the order in which you say the steps: that gives the matrix of the other pipeline.

The two results differ because the stretch always pulls along the $x$ and $y$ axes, and a picture that has been turned lies differently along them.

## Next

Both steps keep the origin in place, as every matrix with two rows and two columns does. But the origin of an image is a corner, and you want to turn a photo about its centre.
