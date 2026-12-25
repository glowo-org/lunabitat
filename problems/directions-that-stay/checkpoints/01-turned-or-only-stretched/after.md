{%- set k = sh.kept -%}
{%- set t = sh.turned -%}
## One of them stays on its line

$$
A{{ k }} = {{ sh.kept_image | tex }} = {{ sh.lam }}\,{{ sh.kept_vec | tex }} \qquad\qquad A{{ t }} = {{ sh.turned_image | tex }}
$$

![Faint: your two arrows before the warp. $A{{ k }}$ lies on the dashed line of ${{ k }}${% if sh.lam_negative %}, on the other side of the origin{% endif %}. $A{{ t }}$ has left the line of ${{ t }}$: the gray curve shows the turn.](figure:one_stays)

So ${{ k }}$ is an eigenvector of $A$, with the eigenvalue ${{ sh.lam }}$. {% if sh.lam_negative %}The eigenvalue is negative: $A{{ k }}$ is {{ sh.size }} times as long as ${{ k }}$ and points the opposite way. The line is the same one, so the direction has stayed.{% else %}$A{{ k }}$ is {{ sh.size }} times as long as ${{ k }}$, on the same line.{% endif %}

The other arrow shows how to test. The first entry of ${{ t }}$ is multiplied by ${{ sh.ratios[0] }}$ and its second entry by ${{ sh.ratios[1] }}$. Those are two different numbers, so $A{{ t }}$ is no multiple of ${{ t }}$. One entry alone never decides it: an arrow keeps its direction only when **both** entries are multiplied by the same number.

For the tracker this means: an edge that runs along ${{ k }}$ in the first frame runs along ${{ k }}$ in the second frame too. An edge along ${{ t }}$ does not.

## The whole line stays

Take any multiple $c\,{{ k }}$ of your eigenvector. The map is linear, so

$$
A\,(c\,{{ k }}) = c\,A{{ k }} = {{ sh.lam }}\,(c\,{{ k }})
$$

Every arrow on the line of ${{ k }}$ is multiplied by the same ${{ sh.lam }}$. So an eigenvalue does not belong to one arrow. It belongs to a whole line through the origin, and every arrow on that line, except the zero vector, is an eigenvector as good as yours.

## Next

This time ${{ k }}$ was handed to you, and one product was enough to test it. Nobody can test every arrow of the plane. The next step finds the eigenvalues first, from the four numbers of $A$.
