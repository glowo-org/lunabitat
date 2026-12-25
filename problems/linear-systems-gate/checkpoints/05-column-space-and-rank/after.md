{% set s = fifth -%}
{% set X = "K" if case == "landings" else "T" -%}
## Count the pivots, take the columns of ${{ X }}$

Column 2 of ${{ X }}$ is ${{ s.ratio }}$ times column 1, so it adds no new direction. Elimination finds a pivot in columns 1 and 3 only, and its last row comes out zero:

![Left: your matrix. Right: what elimination leaves of it, with its pivots (blue). The columns that have a pivot are shaded on the left.](figure:pivot_columns)

Two pivots: ${{ X }}$ has **rank** 2, and a basis of its column space has 2 vectors, for example columns 1 and 3 of ${{ X }}$ itself:

$$
({{ s.basis[0] | join(", ") }}) \qquad ({{ s.basis[1] | join(", ") }})
$$

{% if case == "landings" -%}
The right-hand side takes the same steps and becomes $\left({{ s.z | join(", ") }}\right)$. The last row then reads $0 = {{ s.last }}$, so the system has a solution only for $k = {{ s.k }}$.

![Your three source points lie on one line through the centre of the image (green). Each has its $x'$ beside it.](figure:along_the_line)

The picture says the same. Along a line of the source, the $x'$ of a warp changes evenly. Point 3 is point 1 plus ${{ s.t }}$ times the step from point 1 to point 2, and the $x'$ follow:

$$
k = {{ s.work }} = {{ s.k }}
$$

A third match on that line tells you nothing new: its $x'$ agrees with the other two, or it contradicts them.
{%- else -%}
A vector of the column space is $\alpha$ times the first of these plus $\beta$ times the second, and its last entry is $\beta$. For a point of the output that entry is 1. So the estimate reaches the points $({{ s.h | join(", ") }}) + \alpha\,({{ s.u | join(", ") }})$ and no others: one line of the output.

![Every point that the estimate reaches lies on the purple line; the purple point is the one with $\alpha = 0$. The column $x = {{ third.at }}$ (dashed) meets the line in one point (green).](figure:reached_line)

On the column $x = {{ third.at }}$, the first entry fixes $\alpha$, and the second entry is then $k$:

$$
{{ s.first }} \;\Longrightarrow\; \alpha = {{ s.alpha }} \qquad k = {{ s.work }} = {{ s.k }}
$$
{%- endif %}

The slip here is to read the basis off the matrix that elimination leaves. Its columns 1 and 3, $\left({{ s.left[0] | join(", ") }}\right)$ and $\left({{ s.left[1] | join(", ") }}\right)$, both end in 0, and so does every combination of them. But ${{ X }}$ reaches its own third column, which ends in 1. Row operations keep the null space of a matrix, but they can change its column space, as they did here. The pivots say which columns to take, and you take them from ${{ X }}$.

If this checkpoint was harder than it should be, the practice problem for it is *None, One or a Line of Them*, whose checkpoint 3 finds such a $k$.

## The block is done

With this gate accepted, the block *Linear systems, inverses and determinants* is behind you.

The next block is *Bases and orthogonality*, and it starts with *A Grid of Your Own*. There, the $A z + t$ of this gate gets another meaning: $z$ is an address on a slanted grid, the columns of $A$ are the steps of the grid, and $t$ is the point where it starts.
