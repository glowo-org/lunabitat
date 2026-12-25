## A layer may carry a minus sign

Multiply, and each eigenvector shows its eigenvalue:

$$
K a = {{ four.Ka | tex }} = {{ four.la }}\,a \qquad\qquad K b = {{ four.Kb | tex }} = {{ four.lb }}\,b
$$

A symmetric matrix is the sum of its layers $\lambda\,q q^\top$, with $q$ an eigenvector of length 1, as in *Two Stretches at Right Angles*. Your kernel has two of them, because its third eigenvalue is 0.

![Your kernel as the sum of its two layers. A light cell is positive, a darker cell is negative, and a cell in between is 0.](figure:kernel_layers)

These are also the layers of its singular value decomposition. A singular value is never negative, so a negative eigenvalue hands its sign to one of the two vectors: $\lambda\,q q^\top = \lvert \lambda \rvert\,(-q)\,q^\top$, with $u = -q$ and $v = q$.

**For a symmetric matrix, $\sigma = \lvert \lambda \rvert$**, as *Turn, Stretch, Turn* already said. The stronger layer is the one whose eigenvalue is larger in size. For your kernel that is ${{ four.lam1 }}$, with the eigenvector ${{ four.strong }}$. Divide by ${{ four.strong }} \cdot {{ four.strong }} = {{ four.n1 }}$, once for both copies of ${{ four.strong }}$, so that each has the length 1:

$$
K_1 = \frac{ {{ four.lam1 }} }{ {{ four.n1 }} }\; {{ four.strong }}\,{{ four.strong }}^\top = {{ four.K1 | tex }}, \qquad \lVert K - K_1 \rVert_F = \lvert {{ four.lam2 }} \rvert = {{ four.size2 }}
$$

## The slip

The slip is to keep the layer of ${{ four.lam2 }}$, because ${{ four.lam2 }}$ is the larger number. Its layer is the weaker one: that kernel misses $K$ by ${{ four.size1 }}$, not by ${{ four.size2 }}$.

Another slip is to write $\lvert \lambda \rvert\,q q^\top$: the minus sign is lost, and every entry has the wrong sign.

## Two passes for nine weights

$K_1$ is a number times ${{ four.strong }}\,{{ four.strong }}^\top$. So filter every row with ${{ four.strong }}^\top$, every column with ${{ four.strong }}$, and multiply by ${{ four.factor }}$.

The same cut leads to a kernel you may know:

![The plus-shaped blur as the sum of its two layers. Again, a cell in between is 0.](figure:plus_blur)

The plus-shaped blur has the eigenvalues $6$ and $-3$. Its first layer is the column $(1, 2, 1)$ times the row $(1, 2, 1)$: the binomial kernel, which `cv2.GaussianBlur` uses, divided by 16, for 3 by 3 with sigma 0.

## What to practise next

Layers do more than make a table smaller. Turn every $\sigma$ that is not zero into $1/\sigma$ and exchange $u_i$ with $v_i$, and the layers undo a matrix as far as it can be undone. *The Nearest Thing to an Inverse* is about that.
