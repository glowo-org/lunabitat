{%- set sh = colour.show -%}
## In, act, back

The three steps are three matrices. $P^{-1}$ leads into luma and chroma, $D$ acts there, and $P$ leads back:

$$
A = P\,D\,P^{-1}
$$

Read the product from right to left, in the order in which a pixel meets the matrices, as in *Order of Composition*. For your numbers:

$$
P D = {{ sh.PD | tex }} \qquad A = P D \cdot P^{-1} = {{ sh.A | tex }}
$$

Follow your pixel through the three steps:

$$
y = {{ colour.y | tex }} \ \xrightarrow{\ P^{-1}\ }\ {{ sh.cy | tex }} \ \xrightarrow{\ D\ }\ {{ sh.dcy | tex }} \ \xrightarrow{\ P\ }\ {{ sh.out | tex }}
$$

![Your pixel through the three steps. The coloured bars are RGB numbers. The gray bars are coordinates in your basis: $D$ leaves the first one alone and multiplies the other two by ${{ sh.s }}$.](figure:in_act_back)

## One map, two matrices

$D$ and $A$ are not two maps. They are the same map, written in two bases. $D$ is its matrix when pixels are written in luma and chroma. $A$ is its matrix when pixels are written in RGB. Two matrices that are linked like this, $A = P D P^{-1}$ for some invertible $P$, are called **similar**.

The order of the three factors matters. The product $P^{-1} D P$ has the same three matrices, and it is another map:

$$
P^{-1} D P = {{ sh.reversed | tex }}
$$

It takes the RGB numbers for coordinates, then multiplies the green and blue values by ${{ sh.s }}$ as if they were chroma. The grey pixel shows that it is wrong. It sends $(1, 1, 1)$ to $({{ sh.reversed_grey | join(", ") }})$, and your $A$ leaves grey alone.

## What the matrix does to the bars

Look at the rows of your $A$. Each row sums to 1, as the test of the note needs. And $A$ can be written without any chroma axis:

$$
A x = {{ sh.blend }} \qquad \text{where} \quad \ell = {{ sh.luma_formula }} \quad \text{is the luma of } x
$$

To see why, split $x$ into its grey part $\ell\,p_1$ and the rest, $x - \ell\,p_1$, which is pure chroma. The map keeps the first part and multiplies the second by $s$. Their sum is $s\,x + (1 - s)\,\ell\,p_1$.

Your pixel has the luma $\ell = {{ sh.luma_y }}$:

![Your pixel before and after. The dashed line is its luma, the same in both pictures. The distance of each bar from that line is multiplied by ${{ sh.s }}${% if sh.s_negative %}, so a bar above the line goes below it and a bar below it goes above{% endif %}.](figure:before_after)

This is how torchvision does it: `adjust_saturation` blends each pixel with its grey version, $s$ times the pixel and $1 - s$ times the grey. It never forms a chroma coordinate. The formula needs only the grey axis and the luma weights, so your two chroma axes do not appear in $A$. Any two other axes in the same plane would give the same matrix. The basis was a tool to find the map, and the map does not depend on the tool.

{% if not sh.s_half -%}
With a factor outside the range from 0 to 1, a channel can leave the range that a screen can show. A library then cuts the values off at the ends of the range.
{%- endif %}

## Next

Here you knew the map in a special basis and wanted it in the usual one. In the next checkpoint neither basis is special: two programs do not agree on which way the axes of a camera point.
