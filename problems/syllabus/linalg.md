# Linear algebra (`linalg`)

kind: foundation
serves: all nine other subjects. `cv` warps images and models cameras with it, `probability` builds covariance and Gaussians on it, `signals` reads a transform as a change of basis, `ml` and `deep-learning` write every model as matrices, `generative` and `rl` need low rank to tune large models.
aim: read a matrix as a map of space, solve and fit with it, and take it apart into eigenvectors and singular vectors, by hand in small cases and in code in large ones.

The cut follows the question that is asked of a matrix. Stage 1: what does it do, and can it be undone? Stage 2: what is the best answer when there is no exact one, and along which directions does the matrix act? Every other subject can start after stage 1. After the core the way branches into matrices that are too large to take apart, and into sets of matrices that are curved, such as the rotations.

Left out on purpose: abstract vector spaces, proofs about determinants, the Jordan form, complex eigenvalues beyond a first look. Homogeneous coordinates and rotations of space live in `cv`, covariance and principal components in `probability`, Jacobians and Hessians in `calculus`.

## 1 — Vectors, matrices and linear systems
kind: core
needs: none
goal: see a small matrix as a map of the plane or of space, solve a linear system by hand, and say what a matrix can reach, what it destroys, and when it can be undone.
read: Strang, Introduction to Linear Algebra, chapters 1 to 3 and 5; Deisenroth, Faisal and Ong, Mathematics for Machine Learning (free online), chapter 2; 3Blue1Brown, Essence of Linear Algebra (videos).

### vectors-and-dot-products — Vectors and dot products
goal: treat a list of numbers as a point or an arrow, measure it, and compare it with others.
train: small numbers by hand, typed in; short functions on arrays, such as ranking a table of vectors by likeness.
gate: vectors-gate
- linear-combinations: mix vectors with weights, and find the weights that reach a given point
- dot-product: get lengths, distances, angles and the cosine similarity from dot products, and say when ranking by distance and by angle disagree · after: linear-combinations
- vector-projection: split a vector into its shadow on another one and the rest, and get from this the distance of a point from a line or a plane · after: dot-product
- cross-product: get from two vectors in space the one at right angles to both, and read an area and a side (left or right) from it · after: dot-product

### linear-transformations — Matrices as linear maps
goal: look at a small matrix and say what it does to a picture; build and chain such maps.
train: by hand on 2×2 and 3×3 cases, with a figure of the unit square before and after; code that applies a chain of maps to many points.
gate: linear-maps-gate
- matrix-vector-product: compute Ax as a mix of the columns of A, and as dot products with its rows · after: dot-product
- plane-transformations: read a map of the plane off the places where the basis vectors land, and write rotations, scalings, shears and reflections as matrices · after: matrix-vector-product
- matrix-multiplication: multiply matrices as one map after another, and find the wrong order or shape in a chain · after: matrix-vector-product
- matrix-transpose: swap rows and columns, move a matrix from one side of a dot product to the other, and transpose a product · after: matrix-multiplication

### linear-systems — Linear systems, inverses and determinants
goal: solve Ax = b, or say why it cannot be solved or has many answers, and know when a map can be undone.
train: elimination by hand on systems with none, one or many answers; a short solver in code, checked by tests.
gate: linear-systems-gate
- gaussian-elimination: solve a system by elimination and back substitution, and keep the steps as an LU factorization · after: matrix-multiplication
- column-space-and-rank: say which outputs a matrix can reach, and count its independent directions by the pivots · after: gaussian-elimination
- null-space: find the directions that a matrix sends to zero, and write all solutions of a system with them · after: column-space-and-rank
- matrix-inverse: undo a map with its inverse, know when there is none, and solve a system without forming it · after: gaussian-elimination
- determinant: read the determinant as the signed stretch of an area or a volume, multiply it along a chain, and see a collapse in its zero · after: plane-transformations, matrix-inverse

## 2 — Least squares, eigenvectors and the SVD
kind: core
needs: linalg/1
goal: fit a model to more data than unknowns, find the directions that a matrix only stretches, split any matrix into rotation, stretch, rotation, and say which of the three a new problem calls for.
read: Strang, Introduction to Linear Algebra, chapters 4, 6 and 7; Deisenroth, Faisal and Ong, Mathematics for Machine Learning, chapters 3 and 4; Boyd and Vandenberghe, Introduction to Applied Linear Algebra (free online), chapters 5, 12 and 13.

### bases-and-orthogonality — Bases and orthogonality
goal: choose the axes in which a problem is easy, and move vectors and maps between axes.
train: coordinates and changes of basis by hand; a drifted rotation to test and repair; an orthonormal frame built in code.
gate: orthogonality-gate
- basis-and-dimension: tell whether one of several vectors is spare, pick a basis, and find the coordinates of a vector in it · after: column-space-and-rank
- change-of-basis: write the same vector, or the same map, in another basis · after: basis-and-dimension, matrix-inverse
- orthogonal-matrices: recognize the matrices that keep lengths and angles, rotations and reflections, whose inverse is their transpose · after: matrix-transpose, matrix-inverse
- gram-schmidt: build an orthonormal basis from any vectors, and keep the steps as a QR factorization · after: vector-projection, basis-and-dimension, orthogonal-matrices

### least-squares-problems — Least squares
goal: find the best answer to a system that has no exact one, and know it by its error, which stands at a right angle.
train: projections and small fits by hand; lines, planes and curves fitted to noisy points in code, on data where a careless solver loses the answer.
gate: least-squares-gate
- orthogonal-projection: project a vector onto the column space of a matrix, and check the answer by the right angle of what remains · after: vector-projection, column-space-and-rank, matrix-transpose
- least-squares: turn "fit a line, a plane or a polynomial to these points" into a system with too many equations, and solve it by the normal equations · after: orthogonal-projection, matrix-inverse
- qr-least-squares: solve the same problem through QR, and show on numbers why the normal equations lose digits · after: least-squares, gram-schmidt
- regularized-least-squares: weigh the equations, or add a price on the size of the answer (ridge, damping), and say what the price costs · after: least-squares

### eigenvalues — Eigenvalues and eigenvectors
goal: understand a square matrix through the directions it only stretches.
train: eigenvalues of 2×2 and 3×3 matrices by hand; the long run of a repeated map; power iteration in code, with a forecast of its speed.
gate: eigen-gate
- eigenvalues-and-eigenvectors: find the directions that a matrix only stretches, and by how much · after: determinant, null-space
- diagonalization: take powers of a matrix through its eigenvectors, and foresee growth, decay or swinging of a repeated map · after: eigenvalues-and-eigenvectors, change-of-basis
- power-iteration: find the largest eigenvalue and its vector by multiplying again and again · after: diagonalization
- spectral-theorem: split a symmetric matrix into stretches along perpendicular axes · after: eigenvalues-and-eigenvectors, orthogonal-matrices
- quadratic-forms: tell a bowl, a saddle and a flat valley apart by the signs of the eigenvalues, and test whether a matrix is positive definite · after: spectral-theorem

### singular-value-decomposition — The singular value decomposition
goal: split any matrix into rotate, stretch, rotate, and use the split to compress, to solve, and to judge how safe a solve is.
train: small cases by hand through the eigenvectors of AᵀA; one's own photo compressed to rank k in code; systems with missing rank.
gate: svd-gate
- svd: read A = UΣVᵀ as rotate, stretch, rotate, and find the three factors of a small matrix · after: spectral-theorem
- low-rank-approximation: keep the largest singular values to get the best matrix of a given rank, and name the error, in the Frobenius and in the spectral norm, before computing it · after: svd
- condition-number: measure a matrix by its largest and smallest stretch, and predict from their ratio how much a solve amplifies errors · after: svd
- pseudoinverse: pick the shortest among many answers, or among many nearest answers · after: svd, least-squares
- homogeneous-least-squares: find the unit vector that makes Ax smallest, as the last singular vector · after: svd

## 3 — Large-scale matrix computation
kind: deep
needs: linalg/2, probability/2
goal: get spectra, solutions, roots and nearest orthogonal matrices of matrices that can only be multiplied with, in the arithmetic a GPU is good at.
read: Halko 2009, Finding structure with randomness; Martinsson 2020, Randomized Numerical Linear Algebra: Foundations & Algorithms; Murray 2023, Randomized Numerical Linear Algebra: A Perspective on the Field With an Eye to Software; Amsel 2025, The Polar Express.

Open questions: which matrix computations can be had from a few products in low precision; how much accuracy training really needs from them; error estimates that are cheap enough to be used.

### iterative-methods — Iterative methods
goal: solve and inspect a huge system through matrix–vector products alone, and foresee the number of steps.
train: code with a limit on the number of products; a written forecast of the steps, made from the spectrum before the run.
- floating-point-error: find where rounding ruins a result, and rewrite the formula so that it does not · after: condition-number
- conjugate-gradients: solve a large symmetric system with products alone, and predict the steps from the spectrum · after: quadratic-forms, condition-number, gram-schmidt
- preconditioning: change a system cheaply so that the same solver needs far fewer steps · after: conjugate-gradients
- lanczos-iteration: estimate the ends of a huge matrix's spectrum from a few products · after: power-iteration, gram-schmidt

### randomized-linear-algebra — Randomized linear algebra
goal: shrink a matrix with random numbers and still know how good the answer is.
train: code against a time limit that the exact method breaks; the error plotted against the size of the sketch.
- random-projections: shrink many vectors to few dimensions while their distances stay (Johnson–Lindenstrauss), and choose how few · after: orthogonal-projection, gaussians-in-high-dimension
- randomized-svd: find the strong part of a big matrix from a random sketch and one more pass · after: random-projections, low-rank-approximation, gram-schmidt
- sketched-least-squares: solve a tall fitting problem on a random mix of its rows, and check the loss of quality · after: random-projections, least-squares
- hutchinson-trace-estimator: estimate the trace of a matrix that is never written down, with random probe vectors · after: covariance-matrix, monte-carlo-simulation

### matrix-functions — Roots and nearest orthogonal matrices
goal: compute the square root, the inverse root and the nearest orthogonal matrix, exactly or with products alone.
train: by hand on 2×2 matrices; in code on a GPU, a target accuracy in as few products as possible.
- polar-decomposition: find the orthogonal matrix nearest to a given one, from its singular vectors · after: svd
- newton-schulz-iteration: reach the nearest orthogonal matrix with products alone, and scale the start so that it converges · after: polar-decomposition, floating-point-error
- matrix-square-root: take roots of a covariance to whiten data or to compare two Gaussians, without an eigendecomposition · after: whitening, newton-schulz-iteration
- kronecker-products: solve with two small matrices in place of the huge one that their product stands for · after: spectral-theorem

## 4 — Rotations, manifolds and equivariance
kind: crossing
needs: linalg/2, deep-learning/4, cv/3
goal: compute, average and descend on rotations and orthogonal matrices without leaving them, and judge when it pays to build a symmetry into a network.
read: Solà 2018, A micro Lie theory for state estimation in robotics; Geist 2024, Learning with 3D rotations, a hitchhiker's guide to SO(3); Cohen 2016, Group Equivariant Convolutional Networks; Bronstein 2021, Geometric Deep Learning; Brehmer 2024, Does equivariance matter at scale?; Bernstein 2025, Modular Manifolds (Thinking Machines Lab, blog).

Open questions: whether built-in symmetry still wins when data and compute grow; training with weights held on a curved set; how to let a network output poses without jumps.

### optimization-on-rotations — Optimization on rotations
goal: move, measure and optimize on the set of rotations as easily as on numbers.
train: by hand, small turns in the plane and in space; in code, refine camera poses, and train a small network that outputs a rotation.
- exponential-map-of-rotations: turn a spin into a rotation and back (exponential and logarithm), and measure the angle between two rotations · after: rotation-representations
- pose-refinement-on-se3: refine a camera pose by small steps that never leave the valid rotations · after: exponential-map-of-rotations, bundle-adjustment
- learned-rotation-representations: choose how a network should output a rotation, and show where a bad choice jumps · after: exponential-map-of-rotations, similarity-alignment, mlp-forward-pass
- optimization-with-orthogonal-weights: descend a loss while a matrix stays orthogonal: step along the surface, then come back to it · after: svd, matrix-calculus, lagrange-multipliers

### equivariant-networks — Equivariant networks
goal: state a symmetry, build it into a layer, and test honestly whether it helps.
train: by hand, a filter turned by quarter turns; on the GPU, a symmetric network against an ordinary one with more data; a written verdict.
- equivariance-tests: state what should happen to the output when the input is turned or shifted, and test a function for it · after: plane-transformations, convolution-layer
- group-convolutions: build a layer whose output turns along with its input · after: equivariance-tests
- learned-equivariance: measure how symmetric an ordinary network has become by training alone · after: equivariance-tests, training-loop
- equivariance-versus-augmentation: compare a built-in symmetry with augmented data at equal cost, over several sizes of data · after: group-convolutions, fair-baselines
