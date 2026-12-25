## What one number keeps

$$
z = X q_1 = \frac{1}{ {{ two.root }} } {{ two.along | tex }}
$$

The scores have the mean 0, and the mean of their squares is $\lambda_1$, the variance along $q_1$:

$$
\frac{1}{ {{ cloud.n }} } \cdot \frac{ {{ two.squares }} }{ {{ cloud.len2 }} } = \frac{ {{ two.square_sum }} }{ {{ two.count }} } = {{ cloud.lam1 }}
$$

Pixel {{ cloud.k }} has the score $z_{{ cloud.k }} = {{ two.zk }}$, and it is rebuilt as

$$
\hat p_{{ cloud.k }} = \mu + z_{{ cloud.k }}\, q_1 = {{ cloud.mean | tex }} {{ two.plus_factor }} {{ cloud.t | tex }} = {{ two.back }}
$$

![Each pixel and its rebuilt pixel (hollow) on the line along $q_1$. The segment between the two is the error.](figure:shadows)

## What is lost is the eigenvalue that was dropped

The rebuilt pixel is the shadow of the pixel on the line. So the error stands at a right angle to $q_1$: it lies along $q_2$, and its length is the size of the pixel's score along $q_2$. For pixel {{ cloud.k }} that is ${{ two.off_k }}$, and the squared error is ${{ two.err2_k }}$.

The mean of the squared scores along $q_2$ is the variance of the cloud along $q_2$:

$$
\text{mean squared error} = \lambda_2 = {{ cloud.lam2 }}
$$

By Pythagoras, the squared distance of a pixel from the mean is its squared score plus its squared error. Take the mean over the pixels: the total variance ${{ one.total }}$ is the ${{ cloud.lam1 }}$ that the scores keep, plus the ${{ cloud.lam2 }}$ that is lost. No other line through the cloud loses less, because no direction keeps more than $q_1$.

## The same as a layer

Put the rebuilt pixels, as seen from the mean, into a table. Its rows are $z_i\, q_1^\top$, so the table is the column of scores times the row $q_1^\top$. That is a **layer**, as in *A Few Layers Are Enough*, and it is the best single layer of $X$. PCA is the [singular value decomposition](concept:svd) of the centred table: the principal directions are its $v_i$, and $\lambda_i = \sigma_i^2 / N$. For your table $\sigma_1^2 = {{ cloud.n }} \cdot {{ cloud.lam1 }} = {{ two.sigma2 }}$.

## The slip

In code the slip is to forget the mean when rebuilding. Then pixel {{ cloud.k }} comes back as $z_{{ cloud.k }}\, q_1 = ({{ two.no_mean }})$. That is the rebuilt pixel as seen from the mean: the whole cloud has moved to the grey at $(0, 0)$.

## Next

The same works with all three numbers of a pixel.
