## Left on paper, right on screen

You found $d = {{ d }}$. On squared paper, that would put $C$ on the {{ paper_side }} of the walk from $A$ to $B$. On the screen, $C$ is on the **{{ side }}**. The triangle's area is ${{ area_abs_tex }}$, so its signed area on the screen is ${{ signed_area_tex }}$: not $\tfrac{d}{2}$, but $-\tfrac{d}{2}$.

![Your three pixels, drawn twice with the same numbers. The green arrow shows which way the walk $A \to B \to C$ goes round: the other way when $y$ points down.](figure:paper_and_screen)

Turning the $y$ axis over is a mirror. Hold a sheet of squared paper up to a mirror: every left turn on it becomes a right turn, and every counter-clockwise walk becomes a clockwise one, but the numbers written on it stay the same. So for pixels:

- $d > 0$: $C$ is on the **right** of $A \to B$, and $A$, $B$, $C$ go round **clockwise** on the screen;
- $d < 0$: $C$ is on the **left**, and they go round **counter-clockwise**.

Yours go round {{ turn }}.

Checkpoint 1 says the same thing in its own words. With $x$ to the right and $y$ down, the right-hand rule sends $z$ into the screen, away from you. So you look at the plane from behind, and from behind every triangle shows its other face.

Neither convention is wrong, but you must know which one you are in. The bank's *Convex Hull of a Shape* asks for the hull counter-clockwise as seen on the screen, and that is why its test on three vertices in a row reads "$< 0$".

The order of the factors matters too: $(C - A) \times (B - A)$ is $-d$, the other side. In checkpoint 1, swapping the order turned the normal round. Here the sign is what tells you the side.

## The orientation test

"On which side of $A \to B$ is $C$?" costs two multiplications and a subtraction. With whole-number pixels the answer is exact: no division, no square root, no angle, nothing to round. This is why geometry on images uses it everywhere.

- **Convex hull.** Go through the points in sorted order, and keep a point only while the outline keeps turning the same way. Each decision is one orientation test.
- **Is a pixel inside a triangle?** It is when it lies on the same side of all three edges: three tests. This is how a rasteriser decides which pixels a triangle covers.
- **Do two segments cross?** They do when the two ends of each segment lie on opposite sides of the other one: four tests.
- **The area of a polygon.** Pick a fixed point, and add up the signed areas of the triangles it makes with each edge. The signs make everything outside the polygon cancel.

## Next

So far the cross product worked on arrows, the differences between points. In the last checkpoint it works on the points themselves, and on lines, once each is written with three numbers.
