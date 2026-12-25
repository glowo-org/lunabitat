## The square roots of the eigenvalues of $A^\top A$

$$
G = A^\top A = {{ w_G | tex }}, \qquad {{ w_poly }} = 0, \qquad \lambda = {{ w_l1 }} \ \text{or} \ {{ w_l2 }}
$$

$$
\sigma_1 = \sqrt{ {{ w_l1 }} } = {{ w_s1 }}, \qquad \sigma_2 = \sqrt{ {{ w_l2 }} } = {{ w_s2 }}
$$

Why $A^\top A$? A matrix moves to the other side of a dot product by being transposed, as *Points as Rows* showed. Move one $A$ over:

$$
\lVert Ax \rVert^2 = (Ax) \cdot (Ax) = x \cdot (A^\top A\,x) = x^\top G\,x
$$

So the squared stretch is a quadratic form, and its matrix $G$ is symmetric. On unit vectors such a form runs from the smallest eigenvalue of its matrix to the largest. Here the squared stretch runs from ${{ w_l2 }}$ to ${{ w_l1 }}$, and the stretch itself from ${{ w_s2 }}$ to ${{ w_s1 }}$.

![The unit circle (thin, black) and what your $A$ makes of it (gray). The two dashed circles have the radii $\sigma_1 = {{ w_s1 }}$ and $\sigma_2 = {{ w_s2 }}$: no step of length 1 comes out longer than the first, or shorter than the second.{% if w_s2 == 1 %} The inner dashed circle lies on the unit circle.{% endif %}](figure:between_circles)

The circle of unit steps lands on an ellipse. That is the ellipse the detector of the opening must look for, and the two singular values are its longest and its shortest radius. Their ratio, ${{ w_s1 }}$ to ${{ w_s2 }}$ here, says how unevenly the second view shows the patch.

## Not the eigenvalues of $A$

The slip is to look for the stretches in the eigenvalues of $A$ itself. {% if not w_eig %}Your $A$ has no real eigenvalue at all: ${{ w_eig_poly }} = 0$ has a negative number under its root. It turns every direction off its line, and it still stretches.{% elif w_eig[0] == w_eig[1] %}Your $A$ has one eigenvalue only, ${{ w_eig[0] }}$: neither ${{ w_s1 }}$ nor ${{ w_s2 }}$.{% elif w_eig_exact %}Your $A$ has the eigenvalues ${{ w_eig[0] }}$ and ${{ w_eig[1] }}$: not ${{ w_s1 }}$ and ${{ w_s2 }}$, whatever their signs.{% else %}Your $A$ has the eigenvalues $\lambda \approx {{ w_eig[0] }}$ and $\lambda \approx {{ w_eig[1] }}$: not ${{ w_s1 }}$ and ${{ w_s2 }}$, whatever their signs.{% endif %} An eigenvalue belongs to a direction that $A$ keeps on its own line. A singular value asks only how long $Ax$ is, wherever it points. For a symmetric matrix the two agree up to sign: $\sigma = \lvert \lambda \rvert$.

## Next

You know how much your warp stretches at most and at least. Next: in which directions.
