{%- set sh = colour.show -%}
## In, act, back

$P^{-1}$ leads into luma and chroma, $D$ acts there, and $P$ leads back. The step that acts first stands on the right, next to the pixel:

$$
A = P\,D\,P^{-1} = {{ sh.PD | tex }} {{ sh.T | tex }} = {{ sh.A | tex }}
$$

where the first matrix is $PD$. Follow your pixel $y$ through the three steps:

![The coloured bars are RGB numbers. The gray bars are coordinates in your basis: $D$ leaves the first one alone and multiplies the other two by ${{ sh.s }}$.](figure:in_act_back)

So $D$ and $A$ are the same map, written in two bases: $D$ is its matrix for pixels in luma and chroma, and $A$ is its matrix for pixels in RGB. Two matrices that are linked like this, $A = P D P^{-1}$ for some invertible $P$, are called **similar**.

## The other order

The common slip is $P^{-1} D P$. It has the same three factors, but it starts with $P$, so it takes the RGB numbers for coordinates. A grey pixel shows that it is wrong: it sends $(1, 1, 1)$ to $({{ sh.reversed_grey | join(", ") }})$, and your $A$ leaves grey alone.

## Next

Here one basis was special and the other was the usual one. Next, neither is special: two programs do not agree on which way the axes of a camera point.
