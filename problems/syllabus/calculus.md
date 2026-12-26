# Calculus (`calculus`)

kind: foundation
serves: `ml` and `deep-learning` (gradients, the chain rule, descent), `probability` (integrals, change of variables), `cv` (image gradients, refining cameras), `generative` (differential equations, moving densities, noise in continuous time), `rl` (objectives with a constraint or a price).
aim: differentiate anything a model is made of, know why a descent is slow or explodes, integrate and change variables, and follow a cloud of points, with or without noise, through time.

Three core stages: slopes, curvature and integrals, motion. Stage 1 is what a first network and a first bandit need, and no more. Stage 2 is what Gaussians, cameras and deep networks stand on. Stage 3 is short and comes just before it is used: diffusion and flow models are differential equations. It stands here and not in `generative`, because in it the field, the noise and the density are given; whatever is learned from data belongs there. Of noise in continuous time it holds only the three skills that samplers and rewards for image generators use. The theory of stochastic differential equations is a branch of `generative`.

Left out on purpose: limits and continuity as theory, techniques of integration beyond the common ones, series beyond Taylor, vector calculus beyond the divergence, measure theory. Backpropagation is in `deep-learning`, gradients of expectations are in `probability`.

## 1 — Derivatives, gradients and descent
kind: core
needs: none
goal: differentiate by hand whatever a small model computes, check the result by numbers, and walk downhill with it.
read: Strang and Herman, Calculus Volume 1 (OpenStax), the chapters on derivatives and their applications; Deisenroth, Faisal and Ong, Mathematics for Machine Learning, chapter 5, the first sections; 3Blue1Brown, Essence of Calculus (videos).

### derivatives — Derivatives of one variable
goal: predict what a small change of the input does to the output.
train: slopes from graphs, tables and formulas by hand; a few lines of code that compare a formula with a finite difference.
gate: derivatives-gate
- derivative-as-slope: estimate a derivative from nearby values, and read it as the slope of the best straight line at a point
- differentiation-rules: differentiate powers, products, quotients, and functions inside functions (the chain rule) · after: derivative-as-slope
- exponentials-and-sigmoid: work with the exponential, the logarithm and the sigmoid, with their derivatives, and compute them without overflow · after: differentiation-rules
- minima-and-maxima: find the turning points of a function, and tell minima from maxima · after: differentiation-rules
- taylor-approximation: replace a function near a point by a line or a parabola, and see how fast the error grows · after: differentiation-rules

### gradients-and-descent — Gradients and gradient descent
goal: find the gradient of a function of several variables, and walk down it.
train: gradients by hand on small formulas; a contour plot to read; descents in code that must reach a point within a number of steps.
- gradient: collect the partial derivatives into one arrow, and read off it the direction of steepest climb, at right angles to the level lines · after: differentiation-rules
- multivariable-chain-rule: differentiate through several paths by adding up the products along each · after: gradient
- softmax-and-log-sum-exp: turn scores into probabilities without overflow, and find that the gradient of their logarithm is "what happened minus what was expected" · after: gradient, exponentials-and-sigmoid
- gradient-descent: walk downhill, and tell from the curve whether the step is too small, too large or right · after: gradient, minima-and-maxima
- finite-difference-check: test a gradient worked out by hand with small steps, neither too large nor too small · after: gradient, taylor-approximation

## 2 — Jacobians, curvature and integrals
kind: core
needs: calculus/1, linalg/2
goal: differentiate functions that return vectors, read from the curvature how a descent will go, take better steps, optimize under a constraint, and integrate in one and several variables.
read: Deisenroth, Faisal and Ong, Mathematics for Machine Learning, chapters 5 and 7; Strang and Herman, Calculus Volume 3 (OpenStax), the chapters on differentiation of functions of several variables and on multiple integration; Goh 2017, Why Momentum Really Works (Distill); Petersen and Pedersen, The Matrix Cookbook (to look things up).

### jacobians — Jacobians and matrix calculus
goal: differentiate functions that take and return vectors, without writing out every index.
train: Jacobians of small maps by hand; derivations typed as formulas; code that checks an identity by numbers.
- jacobian-matrix: collect the derivatives of a vector function into a matrix, the linear map that imitates it best near a point, and get from it the slope along any direction · after: gradient, plane-transformations, taylor-approximation
- chain-rule-with-jacobians: multiply the Jacobians of a chain, from the front or from the back, and count which end is cheaper · after: jacobian-matrix, multivariable-chain-rule, matrix-multiplication
- matrix-calculus: derive the gradients of common expressions with vectors and matrices, such as the squared length of Ax − b · after: jacobian-matrix, matrix-transpose

### curvature-and-constraints — Curvature and constraints
goal: say what kind of point a zero gradient marks, step with curvature in mind, and find the best point when not everything is allowed.
train: bowls and saddles with two variables by hand; the number of steps predicted and then counted in code; a non-linear model fitted in ten steps.
- hessian-matrix: collect the second derivatives, and tell a minimum, a maximum and a saddle apart by their eigenvalues · after: jacobian-matrix, quadratic-forms
- convex-functions: recognize a convex function, and use that its only valley is the lowest one · after: hessian-matrix
- step-size-and-curvature: find the largest stable step and the speed of a descent from the largest and the smallest curvature · after: gradient-descent, hessian-matrix, condition-number, diagonalization
- gauss-newton-method: jump to the bottom of the local parabola (Newton); for a sum of squares do it by repeated least squares, with damping when a step fails (Levenberg–Marquardt) · after: hessian-matrix, matrix-calculus, qr-least-squares, regularized-least-squares
- lagrange-multipliers: find the best point on a constraint, where the two gradients line up, and use the multiplier as a price in place of the constraint · after: gradient-descent

### integrals — Integrals and change of variables
goal: integrate in one and several variables, by formula where there is one and by numbers where not, and change coordinates correctly.
train: integrals by hand typed as numbers; numerical integration in code; areas and volumes under a change of coordinates.
- definite-integrals: add up a rate or an area, from an antiderivative where one is found (by substitution or by parts) and with thin strips where not · after: differentiation-rules
- multiple-integrals: integrate over a region of the plane, in either order · after: definite-integrals, gradient
- change-of-variables-in-integrals: change coordinates in an integral, and carry the stretch along as the determinant of the Jacobian · after: multiple-integrals, jacobian-matrix, determinant

## 3 — Differential equations: flows, densities and noise
kind: core
needs: calculus/2, probability/4
goal: simulate motion with and without noise, say how a whole density moves with it, and trade noise for a steady drift.
read: Holderrieth 2025, An Introduction to Flow Matching and Diffusion Models, the parts on flows, on diffusions and on the continuity equation; Strang and Herman, Calculus Volume 2 (OpenStax), the chapter that introduces differential equations; Särkkä and Solin 2019, Applied Stochastic Differential Equations (free online), chapters 2 and 3.

### ordinary-differential-equations — Ordinary differential equations and moving densities
goal: follow a point, and then a whole cloud of points, through a field of arrows, with as few evaluations as the accuracy allows.
train: simple equations and divergences by hand; solvers in code whose error must fall at the promised rate, with a limit on evaluations; a predicted density against a histogram of moved points.
- velocity-fields: read dx/dt = f(x, t) as a field of arrows, and follow a point through it · after: derivative-as-slope, linear-combinations
- linear-differential-equations: solve dx/dt = ax + b by hand, and see growth, decay and the pull to a fixed point · after: velocity-fields, exponentials-and-sigmoid
- euler-method: follow an equation by small straight steps, measure how the error falls with the step, and find the step at which it explodes though the true path is calm · after: linear-differential-equations, step-size-and-curvature
- heun-method: look at the field twice for each step, and buy accuracy with it · after: euler-method
- divergence: measure how much a field spreads out or draws together at a point · after: jacobian-matrix, velocity-fields
- continuity-equation: write how a density changes when its points move, and test whether a field really carries one density into another · after: divergence, density-and-cdf

### noise-in-continuous-time — Noise in continuous time
goal: simulate a noisy motion, and run it with less noise or more without changing the density at any time.
train: means and spreads by hand; many paths in code against a predicted histogram; two samplers, one noisy and one not, that must agree.
- brownian-motion: simulate a random walk in continuous time, and see why its spread grows with the root of time · after: maps-and-sums-of-gaussians
- euler-maruyama: simulate drift plus noise, with the right scale of the noise for any step · after: brownian-motion, euler-method
- sde-and-ode-with-equal-marginals: add noise to a flow together with a drift along the score that makes up for it, so that the density at every time stays the same · after: euler-maruyama, continuity-equation, langevin-dynamics

## 4 — Differentiable programming
kind: deep
needs: calculus/3, deep-learning/1
goal: differentiate in the direction and to the order that a problem needs, and through solvers and inner optimizations without storing their steps.
read: Baydin 2015, Automatic differentiation in machine learning: a survey; Blondel 2021, Efficient and Modular Implicit Differentiation; Blondel 2024, The Elements of Differentiable Programming.

Open questions: gradients of settings (hypergradients) that are cheap and not biased; learning through long simulations where gradients explode; losses with a stopped gradient, which are the gradient of nothing and work all the same.

### beyond-reverse-mode — Beyond reverse mode
goal: choose the cheapest kind of derivative, and know what a loss with a stopped gradient really does.
train: by hand on small graphs; in code, dual numbers and curvature products under a memory limit; a written answer on where a training with a stopped gradient comes to rest.
- jacobian-vector-products: push a direction through a program along with its value (forward mode), and say when this beats going backward · after: reverse-mode-autodiff, chain-rule-with-jacobians
- hessian-vector-products: multiply by the matrix of second derivatives without ever forming it · after: jacobian-vector-products, hessian-matrix
- stop-gradient-losses: tell what a loss with a stopped gradient pulls toward, and find its resting point · after: reverse-mode-autodiff

### implicit-differentiation — Differentiating through a solution
goal: differentiate the result of an optimization or a simulation with respect to what went into it.
train: by hand on inner problems with one variable; in code, a penalty tuned by its gradient; memory and error of the ways compared.
- implicit-function-gradients: differentiate the solution of an equation or a minimization from the condition it meets · after: hessian-vector-products, gauss-newton-method
- unrolled-differentiation: differentiate through the steps of a solver, and measure the error made by cutting it short · after: implicit-function-gradients
- adjoint-method: get the gradient through a differential equation by solving another one backward · after: unrolled-differentiation, euler-method

## 5 — Optimal transport
kind: crossing
needs: calculus/3, generative/2
goal: compute what it costs to move one distribution into another, move it along the cheapest paths, and see samplers as descents in a space of distributions.
read: Peyré 2018, Computational Optimal Transport; Santambrogio 2016, {Euclidean, metric, and Wasserstein} gradient flows: an overview; Liu 2022, Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow; Tong 2023, Improving and generalizing flow-based generative models with minibatch optimal transport; De Bortoli 2021, Diffusion Schrödinger Bridge; Cao 2026, Gradient Flow Drifting.

Open questions: whether straighter couplings help at large scale and with conditions; bridges between two data sets in high dimension; which descent on distributions the new one-step generators follow.

### transport-plans — Transport plans
goal: find the cheapest way to turn one pile into another, exactly for small ones and fast for large ones.
train: by hand, a few piles on a line; in code, plans under a time limit, and the pairing of noise with images in a batch.
- optimal-transport-plan: match two piles at the least cost, and check by its prices that a plan is the best one · after: joint-and-marginal-distributions, lagrange-multipliers
- sliced-wasserstein-distance: solve the case on a line by sorting, and use it on many random lines in high dimension · after: optimal-transport-plan, inverse-transform-sampling
- gaussian-optimal-transport: move one Gaussian into another by formula, and see the Fréchet distance as the cost · after: optimal-transport-plan, frechet-inception-distance
- sinkhorn-algorithm: get a slightly blurred plan with products alone, and choose the blur · after: optimal-transport-plan, entropy

### transport-in-time — Transport in time
goal: turn plans into motion, with and without noise, and measure what the cheaper motion buys.
train: in code on shapes in the plane; on the GPU, a small flow model with and without paired noise at equal cost.
- dynamic-optimal-transport: compare the energy of flows that link the same two distributions, and find the straight one · after: optimal-transport-plan, continuity-equation
- couplings-and-straight-paths: pair noise and data inside a batch, or retrain on the model's own pairs (rectified flow), and measure whether fewer steps are enough · after: sinkhorn-algorithm, marginal-velocity
- schrodinger-bridges: find the most likely noisy motion between two clouds by correcting both ends in turn · after: sinkhorn-algorithm, sde-and-ode-with-equal-marginals, denoising-score-matching
- wasserstein-gradient-flows: move particles so that a divergence falls, and recognize Langevin sampling as one such descent · after: dynamic-optimal-transport, sde-and-ode-with-equal-marginals, kernel-methods
