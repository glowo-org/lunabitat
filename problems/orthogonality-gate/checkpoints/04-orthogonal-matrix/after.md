## The way back is the transpose

$R$ leads from marker coordinates to camera coordinates. Its columns have length 1 and stand at right angles, so ${R^\top R} = I$, and $R^\top$ leads back. In the image, the slanted edges needed an inverse. Here there is nothing to solve.

{% if pose.mode == "into" -%}
**The point.** The pose turns with $R$, then adds $t$. The way back undoes the last step first: take $t$ off, then turn back.

$$
X_m = R^\top (P - t) = R^\top {{ k4.moved | tex }} = {{ k4.point | tex }}
$$

**The camera.** It has the camera coordinates $(0, 0, 0)$, so the same way back gives its place $C$:

$$
C = R^\top (0 - t) = -R^\top t = {{ k4.origin | tex }}
$$

![The same scene in marker coordinates, with the dashed arrow $C$ to the camera. The green line drops from $P$ straight onto the plane of the sheet.](figure:other_side)

The slip here is to give $-t$ as the place of the camera. That arrow does lead from the marker to the camera, but its entries $({{ k4.minus_v | join(", ") }})$ are counted along the axes of the camera. $R^\top$ counts the same arrow along the axes of the marker.
{%- else -%}
**The point.** The pose takes $C$ off, then turns with $R$. The way back undoes the last step first: turn back, then add $C$.

$$
X_m = R^\top P + C = {{ k4.turned | tex }} + {{ pose.v | tex }} = {{ k4.point | tex }}
$$

**The corner of the marker.** It has the marker coordinates $(0, 0, 0)$, and you want it in camera coordinates. That is the way the pose leads, so $R$ stays as it is:

$$
t = R\,(0 - C) = -R\,C = {{ k4.origin | tex }}
$$

![The same scene in camera coordinates, with the dashed arrow $t$ to the corner $o$ of the marker. The green line joins $P$ to the plane of the sheet, at a right angle.](figure:other_side)

The slip here is to give $-C$ as the corner. That arrow does lead from the camera to the marker, but its entries $({{ k4.minus_v | join(", ") }})$ are counted along the axes of the marker. $R$ counts the same arrow along the axes of the camera.
{%- endif %}

If this checkpoint was harder than it should be, the practice problem for it is *The Transpose Leads Back*.

## The block is done

With this gate accepted, the block *Bases, change of basis and orthogonality* is behind you.

The next block is *Least squares*, and it starts with *The Line Nobody Is On*. The factor $T$ of this gate comes back in *What a Fit Can Reach*, under its usual name $R$: with it, a fit becomes a system that is already triangular.
