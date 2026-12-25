## One product for every direction

$$
\text{variance along } d = d^\top C\, d
$$

With your numbers:

$$
d_1^\top C\, d_1 = {{ sh.sum1 }} = {{ sh.var1_big }}
$$

$$
d_2^\top C\, d_2 = {{ sh.sum2 }} = {{ sh.var2_big }}
$$

Check the first one the long way. The scores of your points along $d_1$ are ${{ sh.scores1 }}$, each divided by ${{ sh.len1 }}$. The mean of their squares is

$$
{{ sh.squares1 }} = {{ sh.var1_big }}
$$

![Each keypoint dropped onto the line along $d_1$ (left) and along $d_2$ (right). The score of a point is the place where it lands, counted from the mean (green).](figure:dropped)

## Why

Write all the scores as one column. It is $Xd$: every row of $X$ times $d$. The rows of $X$ add up to zero, so the scores have the mean 0, and their variance is the mean of their squares:

$$
\frac{1}{N}\,(Xd) \cdot (Xd) = \frac{1}{N}\, d^\top X^\top X\, d = d^\top C\, d
$$

The transpose of the product $Xd$ is $d^\top X^\top$, as in *Points as Rows*.

So $C$ holds the spread of the cloud along every direction, and you no longer need the points.

## The covariance counts twice

Multiplied out, $d^\top C\, d$ is a quadratic form in the two entries of $d$, as in *Bowl, Trough or Saddle*:

$$
d^\top \begin{bmatrix} a & b \\ b & c \end{bmatrix} d = a\,d_x^2 + 2b\,d_x d_y + c\,d_y^2
$$

The slip is to use the two variances on the diagonal and to forget the cross term. For your $d_1$ the diagonal alone gives ${{ sh.diag1 }}$. The cross term {% if sh.cross1_less %}takes ${{ sh.cross1 }}$ away{% else %}adds ${{ sh.cross1 }}${% endif %}, and it is the only part that knows that your cloud lies at a slant.

## Next

The variance changes with the direction. Along which direction is it largest, and how large is it there?
