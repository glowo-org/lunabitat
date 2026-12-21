## What the result shows

$R$ is a rotation. Its columns have length 1 and stand at right angles, so $R^\top R = I$: the transpose of $R$ is its inverse. $R$ leads from marker coordinates to camera coordinates, and $R^\top$ leads back. Nothing has to be solved.

$$
R^\top = \frac{1}{ {{ k4.den }} } {{ k4.Nt | tex }}
$$

{% if pose.mode == "into" -%}
**The camera.** It is the point with the camera coordinates $(0, 0, 0)$. Put that into the pose: $R\,C + t = 0$, so $R\,C = -t$ and

$$
C = -R^\top t
$$

Each entry of $R^\top t$ is a **column** of $R$ dotted with $t$. Leave the $\tfrac{1}{ {{ k4.den }} }$ for the end:

$$
\begin{aligned} {{ k4.origin_work[0] }} \\ {{ k4.origin_work[1] }} \\ {{ k4.origin_work[2] }} \end{aligned}
$$

$$
C = -\frac{1}{ {{ k4.den }} } {{ k4.origin_sum | tex }} = {{ k4.origin | tex }}
$$

**The point.** The pose made two steps: first $R$, then the shift $t$. The way back undoes them in the opposite order. Take $t$ off, then turn back:

$$
X_m = R^\top (P - t) \qquad P - t = {{ k4.moved | tex }}
$$

$$
\begin{aligned} {{ k4.point_work[0] }} \\ {{ k4.point_work[1] }} \\ {{ k4.point_work[2] }} \end{aligned}
$$

$$
X_m = \frac{1}{ {{ k4.den }} } {{ k4.point_sum | tex }} = {{ k4.point | tex }}
$$

![The same scene in marker coordinates. The dark square is the marker, with its corner $o$ at the origin and its three axes in colour. The dashed arrow $C$ leads to the camera. The green point is $P$, and the dashed green line drops from it straight onto the plane of the sheet.](figure:other_side)

A rotation keeps lengths, so $C$ is as long as $t$: ${{ k4.len_origin }}$, and ${{ k4.len_v }}$. Both arrows join the camera and the corner $o$, from opposite ends and in two frames.

## Two answers that look right

**The translation with its signs changed**, $-t = ({{ k4.minus_v | join(", ") }})$. It has the right length. But its three numbers are counted along the axes of the camera, and the answer must be counted along the axes of the marker.

**The matrix without its transpose**, $-R\,t = \left({{ k4.swapped | join(", ") }}\right)$. Here $R$ leads the wrong way: it takes marker coordinates, and $t$ is already in camera coordinates. {% if k4.swapped_whole %}For your numbers it even comes out whole, and it has the right length too, so nothing warns you.{% else %}The fractions are a warning: your pose was made so that the right answer is whole.{% endif %}
{%- else -%}
**The corner of the marker.** It is the point with the marker coordinates $(0, 0, 0)$. Put that into the pose:

$$
t = R\,(0 - C) = -R\,C
$$

Here $R$ is used as it is: $C$ is in marker coordinates, and $R$ leads from there into the camera. Each entry of $R\,C$ is a **row** of $R$ dotted with $C$. Leave the $\tfrac{1}{ {{ k4.den }} }$ for the end:

$$
\begin{aligned} {{ k4.origin_work[0] }} \\ {{ k4.origin_work[1] }} \\ {{ k4.origin_work[2] }} \end{aligned}
$$

$$
t = -\frac{1}{ {{ k4.den }} } {{ k4.origin_sum | tex }} = {{ k4.origin | tex }}
$$

**The point.** It goes the other way, from the camera to the marker. The pose made two steps: first it took $C$ off, then it turned with $R$. The way back undoes them in the opposite order. Turn back with $R^\top$, then add $C$:

$$
X_m = R^\top P + C
$$

Each entry of $R^\top P$ is a **column** of $R$ dotted with $P$:

$$
\begin{aligned} {{ k4.point_work[0] }} \\ {{ k4.point_work[1] }} \\ {{ k4.point_work[2] }} \end{aligned}
$$

$$
X_m = \frac{1}{ {{ k4.den }} } {{ k4.point_sum | tex }} + C = {{ k4.turned | tex }} + {{ pose.v | tex }} = {{ k4.point | tex }}
$$

![The same scene in camera coordinates. The camera is at the origin and looks along $z_c$. The dashed arrow $t$ leads to the corner $o$ of the marker, and the coloured arrows are the marker's three axes. The green point is $P$, and the dashed green line drops from it straight onto the plane of the sheet.](figure:other_side)

A rotation keeps lengths, so $t$ is as long as $C$: ${{ k4.len_origin }}$, and ${{ k4.len_v }}$. Both arrows join the camera and the corner $o$, from opposite ends and in two frames.

## Two answers that look right

**The camera's place with its signs changed**, $-C = ({{ k4.minus_v | join(", ") }})$. It has the right length. But its three numbers are counted along the axes of the marker, and the answer must be counted along the axes of the camera.

**The transpose where it does not belong**, $-R^\top C = \left({{ k4.swapped | join(", ") }}\right)$. The transpose leads from the camera to the marker, and $C$ is already in marker coordinates. {% if k4.swapped_whole %}For your numbers it even comes out whole, and it has the right length too, so nothing warns you.{% else %}The fractions are a warning: your pose was made so that the right answer is whole.{% endif %}
{%- endif %}

Read the two results as places. The camera stands ${{ k4.C[2] }}$ sides of the marker above the sheet: the third entry of $C = ({{ k4.C | join(", ") }})$ counts along the normal of the marker's face. The tip of the tool is ${{ k4.point[2] }}$ {{ "side" if k4.point[2] == 1 else "sides" }} above the sheet.

If this checkpoint was harder than it should be, the practice problem for it is *The Transpose Leads Back*.

<!-- page -->

## One marker, four questions

You looked at one marker in four ways, and each way used one idea of the block.

- **A basis.** In the image, the two edges of the marker are a basis. A pixel has coordinates in it, and you find them by solving a system, because the edges are not at a right angle there.
- **A change of basis.** A map that is simple on the marker has another matrix in pixels, $E\,D\,E^{-1}$. And one vector has other coordinates on every marker.
- **Gram–Schmidt.** Two raw edge directions of space became an exact rotation, and the factor $T$ kept what the process threw away.
- **An orthogonal matrix.** With a rotation, the way back is just the transpose. The basis of the image needed an inverse, with a determinant to divide by. The basis of space did not.

That last difference is the point of the block. Any two vectors that are not on one line make a basis. A basis of unit vectors at right angles is the one in which coordinates are dot products, lengths stay what they are, and the inverse is just the transpose.

Libraries do these steps for you. In OpenCV, `cv2.aruco.ArucoDetector.detectMarkers` finds the corners of the markers in an image, and `cv2.solvePnP` turns the corners of one marker, with its size and the calibration of the camera, into its pose. It returns a rotation and a translation that lead into the camera, $X_c = R\,X_m + t$, with the rotation packed into three numbers; `cv2.Rodrigues` unpacks them into the matrix $R$. Code that reads a pose from a homography has to repair the rotation itself, as you did with Gram–Schmidt. And every library stores poses its own way: before you use one, ask which way it leads.

## The block is done

With this gate accepted, the block *Bases, change of basis and orthogonality* is done.

The next block is *Least squares*. It starts with *The Line Nobody Is On*, and the factor $T$ of this gate comes back in *What a Fit Can Reach*.
