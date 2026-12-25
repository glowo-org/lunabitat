# Reinforcement learning for large models (`rl`)

kind: destination
aim: improve a policy from rewards, first in worlds of a few states, then with networks, then where the policy is a language model or an image generator, and tell a real gain from a cheated one.

Stages 1 and 2 are the basics, kept to what the later stages use: bandits, values, policy gradients, careful steps. Stages 3 and 4 train language models, from preferences and from rewards that a program can check. Stage 5 does the same for image generators. It meets `generative`, but it is core here, since image generators are half of what this destination is about. The branches follow three questions that are open today: what does a reward add, what if nobody can check it, and what if the task takes a hundred steps?

Left out on purpose: control of robots, games of many players, the theory of function approximation, model-based learning and learned worlds. Tree search and Thompson sampling are in Bits & Bobs.

## 1 — Bandits and Markov decision processes
kind: core
needs: calculus/1, probability/1
goal: write a task as a decision process, solve it when its rules are known, and learn it by trying when they are not.
read: Sutton and Barto, Reinforcement Learning: An Introduction (2nd edition, free online), chapters 2 to 6.

### bandits — Bandits
goal: weigh trying against using, and measure what not knowing costs.
train: a few rounds by hand; in code, players that must lose less than a given amount against hidden machines.
- exploration-and-regret: estimate each arm by a running mean, try others by chance now and then (epsilon-greedy), and measure what is lost by not knowing the best one · after: monte-carlo-simulation
- upper-confidence-bounds: choose the arm whose value could still be the highest, and see the margin shrink with use · after: exploration-and-regret
- gradient-bandits: raise the score of what paid better than average, with a softmax over the arms · after: exploration-and-regret, softmax-and-log-sum-exp, gradient-descent

### decision-processes — Markov decision processes
goal: define a task by states, actions and rewards, and compute the best behavior from its rules.
train: three states by hand; grid worlds in code; written, what is missing from a badly chosen state.
- markov-decision-processes: write a task as states, actions, chances and rewards, and find what the state fails to remember · after: conditional-probability
- discounted-returns: add up later rewards with a discount, and see how the discount changes what is best · after: markov-decision-processes, expectation
- bellman-equation: write the value of a state through the values of the next ones, and get the values of a policy from one equation for each state, or by sweeping · after: discounted-returns, conditional-expectation
- value-iteration: find the best policy by improving values, or the policy itself, until nothing changes · after: bellman-equation

### learning-from-experience — Learning from experience
goal: learn values from episodes alone, when the rules are unknown.
train: one update by hand; in code, agents that must solve hidden grid worlds within a number of steps.
- monte-carlo-returns: estimate values by playing to the end and averaging · after: discounted-returns, monte-carlo-simulation
- temporal-difference-learning: learn from the next estimate in place of the end, and see less noise bought with an error of its own · after: monte-carlo-returns, bellman-equation
- q-learning: learn the best behavior while behaving otherwise · after: temporal-difference-learning, value-iteration, exploration-and-regret

## 2 — Policy gradients and deep reinforcement learning
kind: core
needs: rl/1, probability/4, deep-learning/1
goal: train a network policy by its gradient, keep its steps safe, and read a run that goes wrong.
read: Sutton and Barto, chapter 13; Schulman 2015, High-Dimensional Continuous Control Using Generalized Advantage Estimation; Schulman 2017, Proximal Policy Optimization Algorithms; Huang 2022, The 37 Implementation Details of Proximal Policy Optimization (ICLR blog track); Mnih 2013, Playing Atari with Deep Reinforcement Learning; Agarwal 2021, Deep Reinforcement Learning at the Edge of the Statistical Precipice; Murphy 2024, Reinforcement Learning: An Overview.

### policy-gradients — Policy gradients
goal: derive the policy gradient, code it, and make it quiet enough to be useful.
train: one step by hand; in code, a small control task solved within a number of episodes; the noise of four estimators compared.
- reinforce: train a network policy from sampled episodes, by the log-probability of its actions times the return that followed · after: score-function-estimator, markov-chains, gradient-bandits, discounted-returns, training-loop
- baselines-and-advantages: subtract what was expected and drop rewards from the past, without changing the average gradient · after: reinforce, control-variates
- actor-critic: train a second network to predict returns, use it as the baseline, and test whether it predicts anything · after: baselines-and-advantages, temporal-difference-learning
- generalized-advantage-estimation: mix short and long looks ahead with one dial, and find its best setting · after: actor-critic, bias-and-variance-of-estimators

### stable-policy-updates — Trust regions and PPO
goal: use samples more than once without breaking the policy.
train: the loss of single samples by hand; an implementation compared number by number; runs with a wrong price, to be repaired.
- surrogate-objective: learn from samples of an older policy through ratios of probabilities, and see when they blow up · after: baselines-and-advantages, importance-sampling
- kl-constrained-updates: hold the new policy near the old one by a divergence, as a limit or with a price that adjusts itself · after: surrogate-objective, cross-entropy-and-kl-divergence, lagrange-multipliers
- entropy-bonus: pay for staying undecided, and see what too much and too little do · after: reinforce, entropy
- proximal-policy-optimization: stop the gain of a sample once its ratio has moved far enough (PPO), with the details that make it work · after: surrogate-objective, generalized-advantage-estimation, entropy-bonus, adam

### learning-from-fixed-data — Replay, imitation and fixed data
goal: know what can go wrong when the data come from another policy.
train: in code on small worlds, where the failure can be drawn on the map.
- behavior-cloning: copy an expert, watch small mistakes add up, and repair this by asking the expert about one's own states · after: markov-decision-processes, training-loop
- deep-q-networks: learn values with a network, and see why it needs old samples and a slow copy · after: q-learning, training-loop
- offline-reinforcement-learning: learn from a fixed log, find the actions nobody tried whose value is imagined, and mend this by staying near the data · after: deep-q-networks, behavior-cloning

### trustworthy-rl-runs — Trustworthy runs
goal: find out why an agent fails, and say with an error bar which of two is better.
train: logs with planted faults; tables of results over seeds; written, what will an agent do with this reward?
- reward-misspecification: foresee what an agent will do with a badly written reward, and add hints that do not change the best policy · after: value-iteration
- rl-run-diagnosis: read return, divergence, entropy and critic error together, and name the fault · after: proximal-policy-optimization, kl-constrained-updates, loss-curve-diagnosis
- comparing-rl-agents: compare agents over tasks and few seeds, with averages that one lucky run cannot spoil · after: actor-critic, bootstrap, multiple-comparisons

## 3 — Learning from preferences
kind: core
needs: rl/2, language-models/2
goal: learn a reward from human choices, and move a language model toward it without losing the model.
read: Lambert, Reinforcement Learning from Human Feedback (free online book); Ouyang 2022, Training language models to follow instructions with human feedback; Rafailov 2023, Direct Preference Optimization; Gao 2022, Scaling Laws for Reward Model Overoptimization; Ahmadian 2024, Back to Basics: Revisiting REINFORCE Style Optimization for Learning from Human Feedback in LLMs.

### reward-models — Reward models
goal: turn choices into a score, and know what the score really measures.
train: a ranking from a few games by hand; on the GPU, a small reward model tuned on pairs; planted biases to be found.
- bradley-terry-model: get strengths from pairs of winners and losers · after: logistic-regression, maximum-likelihood
- reward-model-training: turn a language model into a scorer of answers, trained on pairs · after: bradley-terry-model, supervised-fine-tuning
- reward-model-biases: find out by edited answers whether a reward model likes length, format or confidence · after: reward-model-training, error-analysis, llm-as-a-judge
- reward-overoptimization: push harder and harder against a learned reward, and find the point where true quality falls · after: reward-model-biases, best-of-n-sampling, reward-misspecification

### language-model-as-policy — A language model as the policy
goal: see generation as an episode, and derive and run the main ways to improve it.
train: by hand on a vocabulary of three; losses in code, checked against exact numbers; on the GPU, a small model moved toward a simple preference.
- text-generation-as-an-mdp: write the writing of an answer as an episode, with states, actions, log-probabilities, masks and the place where the reward falls · after: markov-decision-processes, sequence-log-probability
- kl-regularized-optimum: derive the best policy when leaving the base model has a price: the base times an exponential of the reward · after: lagrange-multipliers, cross-entropy-and-kl-divergence, softmax-and-log-sum-exp
- direct-preference-optimization: train on pairs without a reward model (DPO), and derive why this has the same goal · after: kl-regularized-optimum, bradley-terry-model, supervised-fine-tuning
- rlhf-training-loop: train a small language model by policy gradient against a learned reward, with a price on divergence · after: text-generation-as-an-mdp, reward-model-training, kl-constrained-updates

## 4 — Verifiable rewards
kind: core
needs: rl/3
goal: raise the skill of a small language model on tasks with checkable answers, on one GPU, and read in the run whether the gain is real.
read: Shao 2024, DeepSeekMath; DeepSeek-AI 2025, DeepSeek-R1; Yu 2025, DAPO; Liu 2025, Understanding R1-Zero-Like Training; Yue 2025, Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?; Zhang 2025, A Survey of Reinforcement Learning for Large Reasoning Models.

### group-relative-policy-optimization — Verifiable rewards and GRPO
goal: write the reward, the loss and the run.
train: advantages of a group of answers by hand; in code, a checker that must withstand hidden tricks, and a loss compared number by number; on the GPU, a target on hidden puzzles.
- answer-verifiers: write a checker that accepts every right answer and no wrong one, then try to cheat it · after: answer-extraction, reward-misspecification
- group-relative-advantages: compare answers to one question with each other in place of a critic, and see when a group teaches nothing · after: baselines-and-advantages, text-generation-as-an-mdp
- grpo-objective: write the whole update from samples to gradient, and check it against exact numbers · after: group-relative-advantages, proximal-policy-optimization, kl-constrained-updates
- verifiable-reward-training: raise a small model's score on a puzzle within a GPU budget · after: grpo-objective, answer-verifiers, low-rank-adaptation

### diagnosing-a-reward-run — Diagnosing a run with rewards
goal: tell better reasoning from shorter cuts, luck and faults of the machinery.
train: logs and transcripts from real small runs; a written diagnosis graded by a rubric; code for the measurements.
- entropy-collapse: notice when a model stops trying anything new, trace it to its cause, and slow it down · after: verifiable-reward-training
- reward-hacking: read samples from a run, and find where the reward is earned without doing the task · after: verifiable-reward-training
- difficulty-curricula: choose tasks that are solved sometimes, and measure what too easy and too hard ones cost · after: group-relative-advantages
- base-versus-tuned-evaluation: compare a model before and after over many tries for each question, on tasks it was not trained on, and not only the first try · after: verifiable-reward-training, best-of-n-sampling, paired-comparisons, benchmark-contamination

## 5 — Rewards for image generators
kind: core
needs: rl/4, generative/4
goal: improve a small diffusion or flow model by rewards, in the ways in use today, and notice when it pleases the reward and not the eye.
read: Black 2023, Training Diffusion Models with Reinforcement Learning; Clark 2023, Directly Fine-Tuning Diffusion Models on Differentiable Rewards; Xu 2023, ImageReward; Wallace 2023, Diffusion Model Alignment Using Direct Preference Optimization; Liu 2025, Flow-GRPO; Zheng 2025, DiffusionNFT; Hong 2026, Understanding Reward Hacking in Text-to-Image Reinforcement Learning; Liu 2026, Advances in GRPO for Generation Models: A Survey.

### image-rewards — Rewards for images
goal: score images by taste and by checkable facts, and know the holes of both.
train: one's own ratings of generated images; checkers in code for count, color and place; images that score high and look bad, to be explained.
- image-reward-models: score images by a model trained on human choices, and find out what it secretly likes · after: reward-model-biases, text-to-image-evaluation
- checkable-image-rewards: reward the right number, color and place of things by a detector, and measure how often it errs · after: answer-verifiers, open-vocabulary-detection, text-to-image-evaluation
- reward-diversity-trade-off: measure how variety and naturalness fall while the reward rises, and choose where to stop · after: reward-overoptimization, precision-and-recall-of-generators

### reward-tuning-of-diffusion-models — Reward tuning of diffusion and flow models
goal: write the main updates for a generator that works by denoising.
train: by hand on points in the plane, where the best answer is known; on the GPU, a small generator of simple pictures; each method at equal cost.
- denoising-policy-gradient: see each denoising step as an action of a Gaussian policy, and apply the policy gradient to it (DDPO) · after: ancestral-sampling, surrogate-objective
- flow-grpo: give a noiseless flow sampler the noise that makes its steps have probabilities, and train it with groups of images for one prompt · after: stochastic-samplers, diffusion-flow-equivalence, denoising-policy-gradient, grpo-objective
- reward-backpropagation: send the slope of the reward back through the last steps, and see how fast this finds the reward's holes · after: memory-efficient-training, image-reward-models, deterministic-sampling
- diffusion-dpo: train on pairs of images without a reward model · after: direct-preference-optimization, noise-prediction-training
- reward-weighted-denoising: train toward good and away from bad samples in the denoising loss itself, without any probabilities of steps · after: classifier-free-guidance, conditional-flow-matching, kl-regularized-optimum

## 6 — What reinforcement learning adds
kind: niche
needs: rl/4
goal: design runs that show whether a reward taught something new, and compare rewards with richer signals at equal cost.
read: Khatri 2025, The Art of Scaling Reinforcement Learning Compute for LLMs; Cheng 2026, How RL Reshapes LLM Reasoning; Shao 2025, Spurious Rewards; Liu 2025, Understanding R1-Zero-Like Training; Hochlehnert 2025, A Sober Look at Progress in Language Model Reasoning; Agarwal 2023, On-Policy Distillation of Language Models; Song 2026, A Survey of On-Policy Distillation for Large Language Models; Hübotter 2026, Reinforcement Learning via Self-Distillation; Lightman 2023, Let's Verify Step by Step.

Open questions: whether training with rewards creates skills or only brings them out; laws that predict a long run from a short one; how to use what the world says beyond right and wrong.

### capability-or-elicitation — New capability or elicitation
goal: separate what the base model could already do from what was learned.
train: on the GPU, small models on synthetic tasks where new skills can be told from old ones; written plans and critiques.
- new-skill-tests: design a task and a test that tell a new skill from one that was only rare · after: base-versus-tuned-evaluation, research-questions
- spurious-reward-controls: train with random or wrong rewards, and see how much of the gain stays · after: base-versus-tuned-evaluation, ablation-studies
- objective-biases: show how dividing by length or by the spread of a group favors some answers without intent, and remove it · after: grpo-objective
- rl-scaling-curves: fit the course of short runs, and predict the end of a long one · after: scaling-laws, verifiable-reward-training
- exploration-on-unsolved-tasks: get learning started on tasks that are never solved, by hints, steps or easier relatives, and compare the cost · after: difficulty-curricula

### richer-training-signals — Distillation and process rewards
goal: learn more from each sample than right or wrong.
train: losses in code, checked token by token; on the GPU, a small teacher and student; the same budget for each way.
- on-policy-distillation: let a teacher mark each token of the student's own answers, and compare with copying the teacher's answers · after: knowledge-distillation, behavior-cloning, text-generation-as-an-mdp
- self-distillation-from-feedback: let the same model, shown the solution or the error message, be its own teacher · after: on-policy-distillation, in-context-learning
- process-rewards: value a step of a solution by how often answers that continue from it are right · after: monte-carlo-returns, text-generation-as-an-mdp, best-of-n-sampling
- critic-versus-group-baseline: find out when a learned critic earns its cost against a group of samples · after: actor-critic, group-relative-advantages, seed-variance

## 7 — Rubrics, judges and oversight
kind: niche
needs: rl/4, probability/6
goal: train on tasks without a right answer, attack and repair the judge, and notice when the measure no longer means what it should.
read: Gunjal 2025, Rubrics as Rewards; Mahmoud 2026, Reward Hacking in Rubric-Based Reinforcement Learning; Zhao 2025, One Token to Fool LLM-as-a-Judge; Coste 2023, Reward Model Ensembles Help Mitigate Overoptimization; Baker 2025, Monitoring Reasoning Models for Misbehavior; Taufeeque 2026, The Obfuscation Atlas; Burns 2023, Weak-to-Strong Generalization; Kenton 2024, On scalable oversight with weak LLMs judging strong LLMs.

Open questions: judges that hold against a model trained to please them; early signs of cheating; how people can check work that is beyond them.

### judges-as-rewards — Judges as rewards
goal: build a reward out of written judgments, and make it hard to fool.
train: written rubrics tested on hidden answers; in code, attacks with a limited number of tries; on the GPU, small judges.
- rubric-rewards: split "a good answer" into checks that a judge can make, and turn them into a reward · after: answer-verifiers, inter-rater-agreement
- attacks-on-judges: find cheap text that raises a judge's score and not the quality, then close the hole · after: rubric-rewards, reward-hacking
- reward-model-ensembles: ask several judges, and pay less where they disagree · after: rubric-rewards, reward-overoptimization
- trained-judges: train a judge that gives reasons before its verdict, on cases with a known answer · after: rubric-rewards, verifiable-reward-training

### scalable-oversight — Scalable oversight
goal: see the gap between the reward and the goal while it opens.
train: logs of small runs with a hidden true score; plans for oversight, graded by a rubric.
- proxy-versus-gold-monitoring: follow a cheap and a trusted score through a run with few trusted labels, and set a rule for stopping · after: reward-overoptimization, prediction-powered-inference, sequential-testing
- chain-of-thought-monitoring: detect cheating from what a model writes before its answer, and show what happens when the monitor becomes part of the reward · after: reward-hacking, precision-recall-curves
- weak-to-strong-generalization: train a stronger model on the labels of a weaker one, and measure how much of its skill is recovered · after: knowledge-distillation, supervised-fine-tuning
- oversight-protocols: compare ways in which a weak judge can check a strong model: alone, with an adviser, with two that argue · after: weak-to-strong-generalization, inter-rater-agreement

## 8 — Agents with tools
kind: niche
needs: rl/4
goal: build a small environment with tools, train a model to act in it over many turns, and find out which turn deserved the reward.
read: Yao 2022, ReAct; Jin 2025, Search-R1; Wang 2025, RAGEN; Feng 2025, Group-in-Group Policy Optimization; Zhao 2025, Absolute Zero; Zhu 2025, Establishing Best Practices for Building Rigorous Agentic Benchmarks; Zhang 2025, The Landscape of Agentic Reinforcement Learning for LLMs; Zhang 2026, From Reasoning to Agentic: Credit Assignment in Reinforcement Learning for Large Language Models; Huang 2026, Stable Asynchrony.

Open questions: credit for one step among hundreds; environments that are many, varied and cannot be cheated; what to remember when the context is full.

### agents-and-environments — Agents and environments
goal: write an environment and an agent loop, and measure an agent fairly.
train: in code, small environments (files, a shop, a search index) tested for holes; written, an audit of a benchmark for agents.
- tool-use-loop: let a model call programs and read their answers in a loop, and handle bad calls and endless ones · after: chat-templates-and-loss-masking, answer-extraction
- agent-environments: build an environment that can be reset, hides what must be found out, and is scored by its end state · after: tool-use-loop, answer-verifiers
- tool-output-masking: train on what the model wrote and not on what the tools answered · after: tool-use-loop, grpo-objective
- agent-evaluation: measure success over repeated runs with its cost, and find tasks that are broken or can be cheated · after: agent-environments, bootstrap, benchmark-contamination

### long-horizon-credit — Credit and memory over a long horizon
goal: learn from one reward at the end of a long way.
train: on the GPU, small models in small environments; in code, credit rules compared where the true worth of a step is known.
- turn-level-credit-assignment: share out the final reward among the turns, and check the shares against the true worth of a turn · after: tool-output-masking, agent-environments
- agent-memory: act when not all of the past fits: keep, sum up or drop, and measure what is lost · after: tool-use-loop, key-value-cache
- asynchronous-rl-training: train on samples from an older or slightly different copy of the model, so that nobody waits, and hold the damage down · after: tool-output-masking, memory-efficient-training
- self-generated-tasks: let one model set tasks that another can just solve, and keep the tasks sensible · after: difficulty-curricula, agent-environments
