## Two numbers, three kinds of window

$$
M_A: \ \lambda = {{ lamsA | join(',\\ ') }} \qquad\qquad M_B: \ \lambda = {{ lamsB | join(',\\ ') }}
$$

One gradient $g$ alone has the tensor $g g^\top$. So the layer $\lambda_1 q_1 q_1^\top$ is the tensor of a single gradient along $q_1$, $\sqrt{\lambda_1}$ long, and a window has the same $M$ as two gradients at a right angle, $\sqrt{\lambda_1}$ and $\sqrt{\lambda_2}$ long.

![A flat window, your window ${{ edge_name }}$ and your window ${{ corner_name }}$. Under each are the two gradients at a right angle that have the same structure tensor, $\sqrt{\lambda_1}$ (blue) and $\sqrt{\lambda_2}$ (orange) long.{% if edge == 'pure' %} The second one of the edge has the length 0.{% endif %} All three are drawn to one scale.](figure:flat_edge_corner)

- **Both eigenvalues small**: a flat window. Almost nothing changes in it, in any direction.
- **One large, one {% if edge_lams[1] == 0 %}zero{% else %}near zero{% endif %}**: an edge, like your window ${{ edge_name }}$. {% if edge_lams[1] == 0 %}All its gradients lie on one line{% else %}Its gradients lie nearly on one line{% endif %}, so the window can slide along the edge and look the same.
- **Both large**: a corner, like your window ${{ corner_name }}$. The brightness changes in two directions, and every shift of the window shows.

So the smaller eigenvalue says whether there is a second direction. Shi–Tomasi gives window ${{ corner_name }}$ the score ${{ corner_lams[1] }}$, and window ${{ edge_name }}$ only ${{ edge_lams[1] }}$.

## Harris, without eigenvalues

The eigenvalues add up to the trace and multiply to the determinant, as in *Directions That Stay*, and $R$ is made of just these two:

$$
R = \det M - k\,(\operatorname{tr} M)^2
$$

$$
R_A = {{ detA }} - \tfrac{1}{20} \cdot {{ trA }}^2 = {{ RA }} \qquad\qquad R_B = {{ detB }} - \tfrac{1}{20} \cdot {{ trB }}^2 = {{ RB }}
$$

$R$ is large and positive at a corner, negative on an edge, and near 0 in a flat window. It comes from the four entries of $M$ with no square root, and that saves work when every pixel of an image has a window of its own. *Harris Corner Response* computes this $R$ for a whole image.

## The slip

The larger eigenvalue is no score. Your edge has $\lambda_1 = {{ edge_lams[0] }}$ and your corner only $\lambda_1 = {{ corner_lams[0] }}$: by that number the edge would win. A large $\lambda_1$ says that something is in the window, and nothing more.

## What to practise next

A symmetric matrix is two stretches at right angles, and for a structure tensor the two factors say flat, edge or corner. *Bowl, Trough or Saddle* draws the same matrix as a surface, and shows why a match on an edge is found badly in one direction.
