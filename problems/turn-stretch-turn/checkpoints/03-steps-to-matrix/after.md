## $B = U\,\Sigma\,V^\top$

Each step is a matrix. The step that acts first stands next to $x$, on the right.

- **The last step** puts $e_1$ on $u_1$ and $e_2$ on $u_2$. Its matrix has these landing places as its columns, as in *Where the Basis Lands*: call it $U$.
- **The stretch** is the diagonal matrix $\Sigma$, with ${{ b_s1 }}$ and ${{ b_s2 }}$ on its diagonal.
- **The first step** goes the other way: it puts $v_1$ on $e_1$. The matrix $V$ with the columns $v_1$ and $v_2$ puts $e_1$ on $v_1$, so the step is $V^{-1}$. And $V$ is an [orthogonal matrix](concept:orthogonal-matrices), so its inverse is its transpose: $V^\top$, with $v_1$ and $v_2$ as its **rows**.

$$
B = U\,\Sigma\,V^\top = {{ b_U_tex }} {{ b_S | tex }} \cdot {{ b_Vt_tex }} = {{ b_B | tex }}
$$

![Your patch with $v_1$ and $v_2$; the same patch after the first turn and the stretch; and after the last step, where it is $B$ times the patch. The first part is drawn larger than the other two.{% if b_flip %} From $v_1$ to $v_2$ you turn left, from $\sigma_1u_1$ to $\sigma_2u_2$ you turn right: your $B$ flips the patch.{% endif %}](figure:patch_through)

Check it on $v_1$: $V^\top v_1 = e_1$, then $\Sigma\,e_1 = {{ b_s1 }}\,e_1$, then $U$ puts that on ${{ b_s1 }}\,u_1$. So $B v_1 = \sigma_1 u_1$, as in checkpoint 2.

This product is the **singular value decomposition** of $B$, the SVD. Every matrix has one, and you found it for $A$ already: $V$ and the $\sigma$'s from $A^\top A$, then $U$ from $A v_i = \sigma_i u_i$. The product also shows why $A^\top A$ was the place to look:

$$
B^\top B = V\,\Sigma\,U^\top U\,\Sigma\,V^\top = V\,\Sigma^2\,V^\top
$$

$U^\top U = I$, so the last step drops out. What is left is the $Q \Lambda Q^\top$ of *Two Stretches at Right Angles*: the eigenvectors are the $v$'s, the eigenvalues the $\sigma^2$.

The other product loses $V$ in the same way:

$$
B B^\top = U\,\Sigma\,V^\top V\,\Sigma\,U^\top = U\,\Sigma^2\,U^\top
$$

It has the same eigenvalues, and the $u$'s are its eigenvectors.

## The slip

In the order in which the steps were told, the product is $V\,\Sigma\,U^\top = {{ b_Bt | tex }}$. That is $B^\top$, another warp. In code, `U, s, Vt = np.linalg.svd(B)` gives the factors in the order of the product. The last one is already $V^\top$: the $v$'s are its rows.

## Next

Nothing in the three steps needs a square matrix. The next one has two rows and three columns.
