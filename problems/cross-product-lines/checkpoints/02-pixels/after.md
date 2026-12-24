## Left on paper, right on screen

You found $d = {{ d }}$. On squared paper, that would put $C$ on the {{ paper_side }} of the walk from $A$ to $B$. On the screen, $C$ is on the **{{ side }}**. The triangle's area is ${{ area_abs_tex }}$, so its signed area on the screen is ${{ signed_area_tex }}$: not $\tfrac{d}{2}$, but $-\tfrac{d}{2}$.

![Your three pixels, drawn twice with the same numbers. The green arrow shows which way the walk $A \to B \to C$ goes round: the other way when $y$ points down.](figure:paper_and_screen)

Turning the $y$ axis over is a mirror: every left turn becomes a right turn, but the numbers stay the same. So for pixels:

- $d > 0$: $C$ is on the **right** of $A \to B$, and $A$, $B$, $C$ go round **clockwise** on the screen;
- $d < 0$: $C$ is on the **left**, and they go round **counter-clockwise**.

Neither convention is wrong, but you must know which one you are in. *Convex Hull of a Shape* asks for the corners of a shape counter-clockwise as seen on the screen, so there $d < 0$ for any three corners in a row.

## Next

So far the cross product worked on arrows, the differences between points. In the last checkpoint it works on the points themselves, and on lines, once each is written with three numbers.
