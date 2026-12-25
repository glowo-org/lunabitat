# The way through the ten maps

The way winds. No subject is finished before the next begins; each stage comes because the one after it needs it soon. Keep **two stages open at a time**, three at most: one for pencil and small code, one that ends in something to look at or to run. In the table, `+` means side by side, `then` one after the other. The last column counts the skills met when the step is done.

## The core: 32 stages, 356 skills

| Leg | Step | Stages | Why now | Skills so far |
|---|---|---|---|---|
| 1. To the first two destinations | 1 | `calculus/1` + `probability/1` | Slopes and chance; neither needs anything before it | 19 |
| | 2 | `rl/1` + `linalg/1` | A player that learns by trying needs only these two. Matrices beside it, since the rest of the way speaks their language. **Reinforcement learning reached for the first time** | 42 |
| | 3 | `signals/1` then `cv/1` | Convolution without any Fourier transform, then one's own photos: blur, edges, pyramids, warps. **Vision reached for the first time** | 65 |
| 2. To the third | 4 | `ml/1` + `linalg/2` | The first fitted models; right angles, eigenvectors and the SVD | 96 |
| | 5 | `deep-learning/1` + `calculus/2` | A network from nothing; Jacobians, curvature and integrals, which Gaussians and cameras wait for | 121 |
| | 6 | `probability/2` then `probability/3` | Gaussians, then likelihood, divergence and gradients of an average: the ground of every generator. Begin `cv/3` beside it, as a change from the pencil | 147 |
| | 7 | `ml/2` then `generative/1` | Mixtures lead straight to hidden causes. **Generative modeling reached for the first time** | 167 |
| 3. Networks at work | 8 | `probability/4` + `cv/3` | Intervals, tests and chains; the panorama and the cameras come to an end here | 195 |
| | 9 | `rl/2` + `deep-learning/2` | A policy that is a network needs only a small one; meanwhile depth and convolution | 219 |
| | 10 | `deep-learning/3` + `calculus/3` | Attention; flows and noise in continuous time, just before they are used | 235 |
| | 11 | `generative/2` + `deep-learning/4` | Diffusion and flow matching, and the craft of an experiment to train them honestly. The hardest step of the core: do not add a third stage | 264 |
| | 12 | `language-models/1` + `cv/2` | The same block, fed with text and with pictures: the best moment to see that it is one thing | 288 |
| 4. The heart of the destinations | 13 | `signals/2` then `generative/3` | What noise hides first in an image, then latents, transformers and image tokens | 302 |
| | 14 | `language-models/2` then `rl/3` | Pretrained models on one GPU, then learning from preferences | 321 |
| | 15 | `cv/4` + `rl/4` | Representations with and without words; rewards that a program can check | 342 |
| | 16 | `generative/4` then `rl/5` | Text to image, then rewards for image generators: here all three destinations meet | 356 |

**In time.** At one new skill a day the core takes about a year, at one every second day two. A first study of one's own need not wait for the end: after step 11 the learner can read a paper closely, rebuild a small result and plan an ablation; after step 15 every branch of `cv` and `rl` is open but for its extra needs.

## How soon each destination is reached

| First stage | Stages it needs | Skills in those stages | Skills its own skills build on | Skills before it on the way above |
|---|---|---|---|---|
| `rl/1` | 2 | 19 | 15 | 19 |
| `cv/1` | 3 | 34 | 22 | 53 |
| `generative/1` | 10 | 123 | 86 | 156 |

The way above takes in more than the needs, because it reaches the other destinations meanwhile.

**Shorter ways in.** Stages are for the plan; the prerequisites of single skills are looser. The block `decision-processes` of `rl/1` builds on 6 skills only, `pixels-and-color` of `cv/1` on 6, `image-filtering` on 13. In `generative/1`, `autoregressive-models` can start after 37 skills, and the whole block `likelihood-models` builds on 77. Who longs for a destination can go there early and pick up the rest afterwards.

**If only one destination counted**, its core with all it needs would be: `cv` 21 stages and 253 skills, `generative` 26 and 290, `rl` 31 and 338. Without `rl/5`, `rl` needs 21 stages and 236 skills. The three share most of their way, and the third comes cheaply once two are done.

**What may wait.** `cv/3` (only its branch, `cv/7` and `linalg/4` ask for it), `signals/2` (only `generative/3` and the branches of `signals`), `ml/2` until `generative/1`. **What must not wait:** `linalg/2`, `calculus/2` and `probability/2`; nearly everything after step 5 hangs on them.

## The branches: 24 stages, 195 skills

Nobody should do them all. One branch of a destination as a home, and one or two neighbors: one that carries it (a foundation), one from another destination, since new ideas come from there. A branch may start as soon as its needs are met, also before the core is finished. "Skills under it" counts what its own skills build on, directly or through others; it is the short way in when one topic is wanted early.

### Branches of the destinations

| Branch | Opens after step | Asks for beyond the core | Skills under it | Take it if you want to work on |
|---|---|---|---|---|
| `cv/5` 3D reconstruction | 15 | nothing | 162 | geometry from photos, by optimization and by one network. `signals/4` and `linalg/4` are good companions |
| `cv/6` Self-supervised representations | 15 | nothing | 123 | what makes a representation good, and training without collapse. Neighbor of `generative/6` |
| `cv/7` Failures of vision–language models | 15 | nothing | 180 | the limits of multimodal models, with tests and rewards. A first result can be a good test, which needs little compute |
| `rl/6` What reinforcement learning adds | 15 | nothing | 150 | the science of post-training: limits, scaling, distillation |
| `rl/7` Rubrics, judges and oversight | 15 | `probability/6` (8 skills) | 149 | judges, rubrics, cheating, oversight |
| `rl/8` Agents with tools | 15 | nothing | 121 | environments, tools, credit over a long way |
| `generative/5` Generation in few steps | 13 | `calculus/4` (6) | 157 | generators of one to four steps |
| `generative/6` Representations for generation | 15 | nothing | 203 | codes, features or pixels; models that see and draw |
| `generative/7` Diffusion in continuous time | 11 | nothing | 128 | the theory: stochastic equations, likelihoods, guidance, control. The way into reward tuning as control |
| `generative/8` Memorization and generalization of generators | 13 | `ml/3` (8) | 169 | why generators create, with small and exact experiments. The lightest on the GPU |

### Branches of the foundations

| Branch | Opens after step | Asks for beyond the core | Skills under it | Why one would go there |
|---|---|---|---|---|
| `linalg/3` Large-scale matrix computation | 6 | nothing | 52 | opens `deep-learning/5`; a line of its own in fast matrix computation |
| `linalg/4` Rotations, manifolds and equivariance | 11 | nothing | 104 | companion of `cv/5`; symmetric networks |
| `calculus/4` Differentiable programming | 10 | nothing | 57 | opens `generative/5` and `ml/4`; six skills only |
| `calculus/5` Optimal transport | 11 | nothing | 124 | neighbor of `generative/5` and `generative/7` |
| `probability/5` Sampling from unnormalized targets | 14 | nothing | 131 | between `rl` and `generative`: steering without training |
| `probability/6` The statistics of evaluation | 14 | nothing | 93 | opens `rl/7`; useful to everyone who will publish numbers. If only one foundation branch is taken, take this |
| `signals/3` Inverse problems | 13 | nothing | 133 | restoration, science, medicine: from `generative` to applications |
| `signals/4` Frequency and aliasing in networks | 13 | nothing | 80 | neural fields; companion of `cv/5` |
| `ml/3` Why learning generalizes | 10 | nothing | 85 | opens `generative/8`; learning theory, which many papers take for granted |
| `ml/4` Data attribution and curation | 14 | `calculus/4` (6) | 118 | which data make a model good; useful to all three destinations |
| `deep-learning/5` Optimizers and scale | 12 | `linalg/3` (12) | 109 | how to train; results count for everyone |
| `deep-learning/6` Interpretability | 12 | nothing | 98 | what a network has learned; neighbor of `cv/7` and `rl/7` |
| `language-models/3` Efficient sequence models | 14 | nothing | 104 | architecture; carries long contexts and long agents |
| `language-models/4` Diffusion language models | 14 | nothing | 138 | between `language-models` and `generative` |

### Directions that hold together

- **See**: `cv/6`, then `generative/6`. Question: what is a good representation, for seeing and for drawing?
- **Reward**: `probability/6`, then `rl/7`; or `rl/6`; then `cv/7`. Question: what does a reward really teach, also about pictures?
- **Reward for images**: `generative/7` beside `rl/5`, then `probability/5`. Question: what does a tuned generator draw from, and must one train it at all?
- **Generate**: `calculus/4`, then `generative/5`; or `ml/3`, then `generative/8`. Question: how little computation does a sample need, and what is it a sample of?

## Habits along the way

- When a stage drags, take something short from Bits & Bobs; nothing depends on it.
- The last problem of each branch block should be a small study: a question, a prediction, a run, a paragraph. The craft of `deep-learning/4` fades like any other skill if it is not used.
- From step 11 on, read one paper of the `read:` line whenever a stage ends.
- At each stage of a destination, do at least one problem with data of your own: photos, ratings, prompts.
