---
title: "Projection: a height"
kind: answer
skills: [vector-projection]
fields: [foot, height]
label_foot: "The foot $F$ of the perpendicular from ${{ height_from }}$ to the line through ${{ side[0] }}$ and ${{ side[1] }}$, for $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ and $C = ({{ C | join(', ') }})$: its $x$, $y$, $z$ coordinates from top to bottom"
label_height: "The length of the height from ${{ height_from }}$: the distance from ${{ height_from }}$ to $F$"
---
The same triangle:

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }})
$$

The **height** from ${{ height_from }}$ is the segment from ${{ height_from }}$ to the line through ${{ side[0] }}$ and ${{ side[1] }}$ that meets this line at a right angle. The point $F$ where it meets the line is its **foot**. $F$ does not have to lie between ${{ side[0] }}$ and ${{ side[1] }}$.

![The vertex ${{ height_from }}$ (orange) and the line through ${{ side[0] }}$ and ${{ side[1] }}$ (blue, dashed past the triangle).](figure:height_givens)

## What to submit

- The foot $F$: its $x$, $y$ and $z$ coordinates, from top to bottom.
- The length of the height.
