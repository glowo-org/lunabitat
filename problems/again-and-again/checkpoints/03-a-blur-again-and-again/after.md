{%- set b = bl -%}
## The mean stays, the detail shrinks

$B$ has two kinds of eigenvectors.

A flat image, such as $(1, 1, 1)$, stays as it is, because the three weights of the kernel add up to 1. Its eigenvalue is $1$. A matrix with no negative entries whose rows each add up to 1 is called a **Markov matrix** (some books ask it of the columns). It always keeps a flat image.

An image of pure detail, whose pixels add up to 0, is only multiplied by a number. Each pixel keeps {% if b.keeps_nothing %}nothing{% else %}${{ b.centre }}${% endif %} of itself and gets ${{ b.a }}$ of the other two, and those two add up to minus the pixel itself. So the eigenvalue is ${{ b.centre }} - {{ b.a }} = {{ b.lam }}$.

Your image is a flat one plus its details, and each part is multiplied by the power of its own eigenvalue:

$$
x_0 = {{ b.mean }} \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} + {{ b.detail | tex }} \qquad x_{ {{ b.k }} } = 1^{ {{ b.k }} } \cdot {{ b.mean }} \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} + {{ b.lam_k }} {{ b.detail | tex }} = {{ b.xk | tex }}
$$

So $f = {{ b.lam_k }} = {{ b.f }}$, and the mean ${{ b.mean }}$ is still there after any number of passes.

![Your pixels, pass by pass. Every pass multiplies each detail by ${{ b.lam }}$. The mean never moves.](figure:passes)

{% if b.negative -%}
Your eigenvalue ${{ b.lam }}$ is negative. Every pass throws each pixel to the other side of the mean, so the brightest pixel becomes the darkest. This happens because a pixel keeps less of itself than it takes from each neighbour. The detail still dies out, since each pass leaves only ${{ b.size }}$ of its size.
{%- else -%}
Your eigenvalue ${{ b.lam }}$ is positive, so every pixel stays on its own side of the mean and comes closer to it with each pass.
{%- endif %}

## The mean does not shrink

The slip is to multiply the whole image by ${{ b.f }}$. That gives $({{ b.darker | join(",\\ ") }})$, and the mean has been multiplied by ${{ b.f }}$ too. But your blur moves brightness from pixel to pixel and loses none of it.

On a real image it is the same. For a Gaussian blur, fine patterns have small eigenvalues and large shapes have eigenvalues close to 1. So repeated passes remove noise first, and large shapes much later.

## Next

Your blur kept the mean. The last step takes a filter whose weights do not add up to 1: the numbers grow with every pass, and one pattern grows fastest.
