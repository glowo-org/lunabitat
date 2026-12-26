## One side at a time

At $t = {{ t }}$ the shared part is ${{ w }} - {{ show.ut }} = {{ show.a }}$ pixels wide and ${{ h }} - {{ show.vt }} = {{ show.b }}$ pixels high.

Its width shrinks by {{ u }} pixels per frame. The strip that is lost there is as long as the *other* side, {{ show.b }}. In the same way, its height shrinks by {{ v }} pixels per frame, and that strip is {{ show.a }} long:

$$
{{ u }} \cdot {{ show.b }} = {{ show.side_loss }} \qquad\qquad {{ v }} \cdot {{ show.a }} = {{ show.end_loss }}
$$

![The shared part at $t = {{ t }}$, and the two strips that are lost within the next frame (red). The dark corner lies in both.](figure:two_strips)

Both strips are lost, so the slope is $-{{ show.side_loss }} - {{ show.end_loss }} = -{{ show.loss }}$.

This works for any two numbers $a$ and $b$ that change with time. Write $a'$ and $b'$ for their slopes. The slope of the product is

$$
(a\,b)' = a'\,b + a\,b'
$$

It is called the **product rule**. Each number changes in its turn, while the other one stays as it is at this moment. Here $a' = -{{ u }}$ and $b' = -{{ v }}$.

## The corner

The corner lies in both strips, so you count it twice. That does not change the slope. In a short time $h$ the strips are ${{ u }}h$ and ${{ v }}h$ wide, and the corner has the area ${{ show.slopes }}h^2$. Divide by the time, and it leaves ${{ show.slopes }}h$, which shrinks to 0.

The slip is to multiply the two slopes: $(-{{ u }}) \cdot (-{{ v }}) = {{ show.slopes }}$. That is only the corner. It is also positive, as if the shared area were growing.

## Next

You will come back to the IoU of this slide. First the other score: the distance between the centres. It has no product in it, but a root.
