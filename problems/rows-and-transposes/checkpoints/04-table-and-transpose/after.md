## Every column with every column

$$
D^\top D = {{ Dt | tex }} {{ D | tex }} = {{ G | tex }}
$$

The rows of $D^\top$ are the columns of $D$. So each entry of $D^\top D$ is a column of $D$ dotted with a column of $D$.

![Row 1 of $D^\top$ is $d_1$ (blue), and it meets column 2 of $D$, which is $d_2$ (orange).](figure:gram_product)

$$
D^\top D = \begin{bmatrix} d_1 \cdot d_1 & d_1 \cdot d_2 \\ d_2 \cdot d_1 & d_2 \cdot d_2 \end{bmatrix}
$$

On the diagonal are the squared lengths of the two columns, ${{ G[0][0] }}$ and ${{ G[1][1] }}$. Off the diagonal is their dot product, ${{ G[0][1] }}$, twice, because $d_1 \cdot d_2 = d_2 \cdot d_1$.

A matrix that equals its own transpose, like this one, is called **symmetric**. $D^\top D$ is symmetric for every table $D$, by the rule of checkpoint 2:

$$
(D^\top D)^\top = D^\top (D^\top)^\top = D^\top D
$$

$D^\top D$ is called the **Gram matrix** of the columns of $D$.

## The other product

In $D D^\top$ the rows of $D$ meet the rows: it compares the samples, and here it has three rows and three columns. $D^\top D$ compares the measured quantities, and it stays two by two however many samples the table has.

Vision uses this: stack the brightness gradients $(I_x, I_y)$ of all the pixels of a small window as the rows of a table $D$. Then $D^\top D$ is the **structure tensor**, the four numbers from which *Harris Corner Response* tells a corner from an edge.

When you are not sure where the `.T` goes, ask which rows must meet which columns.
