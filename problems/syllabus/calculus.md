# Calculus (`calculus`)

DRAFT for the owner's review (W-026, job 4).

What CV needs of calculus (D-016): derivatives of images, the chain rule behind backpropagation, and how to walk down to a minimum. By hand on small numbers first, checked by finite differences, then in code. Left out on purpose: limits and proofs for their own sake, tricks for integrals, series beyond Taylor, differential equations.

Reading for the whole subject: 3Blue1Brown, *Essence of calculus* (https://www.3blue1brown.com/topics/calculus); MIT 18.02 *Multivariable Calculus* (https://ocw.mit.edu/courses/18-02-multivariable-calculus-fall-2007/); Parr and Howard, *The Matrix Calculus You Need For Deep Learning* (https://arxiv.org/abs/1802.01528).

## rates — Derivatives in one variable

goal: say how fast an output answers to a small change of its input, by rule and from samples, and replace a curve by a line or a parabola near a point.
read: 3Blue1Brown, *Essence of calculus*, chapters 1 to 5 and 11.

- derivative: the slope at a point as the answer to a small change
- derivative-rules: products, quotients, compositions, exponentials and logarithms · after: derivative
- finite-differences: a derivative from samples: one-sided and central, the second derivative, and the best step size · after: derivative
- taylor-expansion: the line and the parabola that follow a curve near a point, and how far they can be trusted · after: derivative-rules

## gradients — Functions of several variables

goal: find the direction in which a function grows fastest, and the matrix that describes a map near a point.
read: MIT 18.02, unit 2; Khan Academy, *Multivariable calculus* (https://www.khanacademy.org/math/multivariable-calculus).

- partial-derivative: moving one input and holding the others · after: derivative-rules
- gradient: the direction of steepest climb, the slope in any direction, and the right angle with the level curves · after: partial-derivative, dot-product
- jacobian: the matrix that a map looks like near a point · after: partial-derivative, matrix-vector
- hessian: the matrix of second derivatives, and the curvature in every direction · after: gradient, quadratic-forms

## chain — The chain rule

goal: differentiate a composition of many steps, first with matrices and then by walking backwards through its graph.
read: 3Blue1Brown, *Neural networks*, "Backpropagation calculus"; Parr and Howard; CS231n, "Backpropagation, Intuitions" (https://cs231n.github.io/optimization-2/).

- chain-rule: several inputs and several paths: a composition as a product of Jacobians · after: jacobian, matrix-product
- matrix-calculus: the gradients of $a^\top x$, $x^\top A x$ and $\lVert Ax - b \rVert^2$, and of a loss by a whole matrix · after: chain-rule, transpose
- reverse-mode: a computation graph walked backwards: every gradient for the price of about one forward pass · after: chain-rule

## optimization — Walking down to a minimum

goal: tell a minimum from a saddle, choose a method that gets to it, and say why it is slow or does not arrive.
read: Boyd and Vandenberghe, *Convex Optimization* (free, https://web.stanford.edu/~boyd/cvxbook/), chapter 9; Szeliski, *Computer Vision*, appendix A.3.

- critical-points: where the gradient is zero: minimum, maximum or saddle; convex functions · after: hessian
- gradient-descent: the step size, and why a narrow valley makes the walk zigzag · after: gradient, condition-number
- newton-method: a step to the bottom of the parabola; finding roots the same way · after: critical-points, taylor-expansion
- gauss-newton: least squares with a curved model, solved line after line, with damping (Levenberg–Marquardt) · after: jacobian, regularized-least-squares
- lagrange-multipliers: a minimum on a curve or a sphere, where the two gradients line up · after: gradient

## integrals — Adding up

goal: add up a quantity over an interval or an area, by hand and from samples, and change the coordinates it is added up in.
read: 3Blue1Brown, *Essence of calculus*, chapters 8 and 9; MIT 18.02, unit 3.

- integral: area under a curve, and why it undoes the derivative · after: derivative-rules
- numerical-integration: sums of rectangles and trapezoids, and their error · after: integral
- multiple-integral: adding up over an area: mass, centroid, a separable function · after: integral
- change-of-variables: the determinant of the Jacobian as the stretch of a small area; polar coordinates · after: multiple-integral, jacobian, determinant
