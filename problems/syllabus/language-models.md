# Language models (`language-models`)

kind: foundation
serves: `rl`, whose policies are mostly language models; `cv`, whose vision–language models have one inside; `generative`, for tokens, text encoders and models that write and draw.
aim: build a small language model from raw text to generation, tune and use pretrained ones on one GPU, and measure what they can do without being fooled.

The border with `deep-learning`: the transformer block is built there; this map begins at the token. The border with `rl`: everything trained by likelihood is here, and everything done at inference without training (steps of thought, votes, best of many). As soon as a reward or a preference changes the weights, it is `rl`; agents are there too, since the question about them is which step deserved the reward.

Left out on purpose: classical language processing (parsing, tagging, translation), beam search and word vectors (in Bits & Bobs), retrieval systems, collections of prompts, the engineering of serving.

## 1 — A small language model from raw text
kind: core
needs: deep-learning/3, probability/3
goal: go from a text file to a model that writes, with every step built by oneself.
read: Jurafsky and Martin, Speech and Language Processing (3rd edition draft, free online), the chapters "Words and Tokens", "N-gram Language Models" and "Transformers and Pretraining"; Karpathy 2023, Let's build GPT: from scratch, in code, spelled out (video); Holtzman 2019, The Curious Case of Neural Text Degeneration; Hoffmann 2022, Training Compute-Optimal Large Language Models.

### tokens-and-n-grams — Tokens and n-grams
goal: cut text into tokens, and score any model of text in one currency.
train: by hand on a line of text; a tokenizer in code, against a time limit, that must give the same tokens as a reference.
- byte-pair-encoding: learn a vocabulary by merging frequent pairs, encode and decode with it, and trace mistakes in spelling and numbers back to how the text was cut
- n-gram-language-models: write the probability of a text as a product of next steps, and estimate the steps by counting · after: maximum-likelihood
- perplexity: score a model of text by its surprise on held-out text, and compare models with different tokens fairly · after: n-gram-language-models, cross-entropy-and-kl-divergence

### transformer-language-models — Transformer language models
goal: train the two kinds of transformer that text is modeled with, and foresee what a larger one would reach.
train: in code, tests that catch a model that looks into the future; on the GPU, a loss to reach within a fixed time; a forecast of a hidden larger run.
- next-token-training: train on every position at once, with shifted targets, and prove that no position sees the next one · after: small-transformer-training, perplexity
- small-gpt: reach a given loss on a given budget by choosing size, data and schedule · after: next-token-training, byte-pair-encoding
- masked-language-models: train a transformer to fill in hidden tokens, and pool its outputs into one vector for a text · after: next-token-training
- scaling-laws: fit the loss of small runs against size and data, predict a larger run, and split a budget between model and text · after: small-gpt

### text-generation — Generating and scoring text
goal: turn the probabilities of a model into text, and into a score for a given text.
train: samplers checked on fixed scores; by hand on a vocabulary of four tokens; generation that must be equal with and without the cache.
- sequence-log-probability: score a given answer after a given question, with shifts, masks and padding right · after: next-token-training
- temperature-and-nucleus-sampling: sharpen the distribution of the next token or cut its tail, and predict what this does to variety and errors · after: next-token-training
- key-value-cache: keep what was computed for earlier tokens, get the same text much faster, and count the memory · after: temperature-and-nucleus-sampling

## 2 — Pretrained language models at work
kind: core
needs: language-models/1, deep-learning/4
goal: turn a pretrained model into a useful one within 16 GB, get better answers out of it without training, and measure both honestly.
read: Jurafsky and Martin, Speech and Language Processing, the chapter "Post-training"; Brown 2020, Language Models are Few-Shot Learners; Wei 2022, Chain-of-Thought Prompting Elicits Reasoning in Large Language Models; Wang 2022, Self-Consistency; Snell 2024, Scaling LLM Test-Time Compute Optimally; Biderman 2024, Lessons from the Trenches on Reproducible Evaluation of Language Models; Zheng 2023, Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena.

### instruction-tuning — Instruction tuning
goal: tune a pretrained model on examples of answers, and know what it gained and lost.
train: templates and masks in code, tested token by token; on the GPU, a small model tuned to a target on hidden questions.
- chat-templates-and-loss-masking: put a conversation into the format of a model, and train on the answers only · after: sequence-log-probability
- supervised-fine-tuning: tune a pretrained model on few good answers within 16 GB, and see what better data change · after: chat-templates-and-loss-masking, low-rank-adaptation, weight-quantization
- catastrophic-forgetting: measure what a tuned model has lost, or picked up without being asked · after: supervised-fine-tuning, paired-comparisons

### reasoning-at-inference — Reasoning at inference
goal: get a task done without changing the weights, buy better answers with more tokens, and know when it pays.
train: on the GPU with a small model on arithmetic and puzzles; curves of success against tokens spent.
- in-context-learning: teach a task by examples in the prompt, and measure what their number, order and format do · after: sequence-log-probability, temperature-and-nucleus-sampling
- chain-of-thought: let a model write its steps before it answers, and find the tasks where this helps · after: in-context-learning
- self-consistency: sample many answers, take the most frequent, and predict the gain from the rate of right ones · after: chain-of-thought
- best-of-n-sampling: sample until a checker or a score is content, and draw the chance of success against the number of tries · after: self-consistency

### evaluating-language-models — Evaluating language models
goal: run an evaluation oneself, and distrust a number for the right reasons.
train: scoring rules in code, tested on tricky answers; two rankings that differ, by hand; a written critique of an evaluation report.
- benchmark-scoring: score a model by the probability of options or by exact match, with an interval, and see how much the prompt moves the score · after: in-context-learning, confidence-intervals
- answer-extraction: read the final answer out of free text and compare it: numbers, fractions, sets, units · after: chain-of-thought
- benchmark-contamination: test whether a model has seen the questions before · after: benchmark-scoring
- llm-as-a-judge: let a model compare two answers, and measure its agreement with people and its liking for length, position and its own style · after: benchmark-scoring, paired-comparisons

## 3 — Efficient sequence models
kind: niche
needs: language-models/2
goal: build the main ways to make long contexts and fast generation cheaper, and find out what each one gives up.
read: Leviathan 2022, Fast Inference from Transformers via Speculative Decoding; Ainslie 2023, GQA; Katharopoulos 2020, Transformers are RNNs; Gu 2023, Mamba; Dao 2024, Transformers are SSMs; Arora 2023, Zoology; Yuan 2025, Native Sparse Attention; Kimi Team 2025, Kimi Linear; DeepSeek-AI 2025, DeepSeek-V3.2.

Open questions: memory of fixed size that forgets the right things; which small tests predict quality at scale; attention that is sparse in training and in use.

### efficient-attention — Efficient attention
goal: cut the time and memory of generation, and prove what stayed the same.
train: in code, equal outputs in fewer steps; on the GPU, time and memory measured against a prediction; tests that hide a fact in a long text.
- grouped-query-attention: let heads share keys and values, and weigh the memory saved against quality · after: key-value-cache
- speculative-decoding: let a small model propose and a large one check, with exactly the large one's distribution, and predict the gain · after: key-value-cache, importance-sampling
- sparse-attention: let each token see only some others, and count how many layers a fact needs to travel · after: multi-head-attention, receptive-field
- long-context-evaluation: test what a model finds, links and counts in a long text, apart from what it could guess · after: benchmark-scoring, trivial-baselines

### state-space-models — Linear attention, state spaces and experts
goal: replace the growing cache by a state of fixed size, and compare architectures fairly.
train: two or three steps of a recurrence by hand; in code, the same layer computed step by step and all at once; on the GPU, small models on recall tasks.
- linear-attention: rewrite attention without softmax as a running sum, and see what it can no longer look up · after: dot-product-attention, momentum
- selective-state-spaces: build a linear recurrence whose memory depends on the input (as in Mamba), and compute it in parallel · after: linear-attention
- mixture-of-experts: send each token to few of many sub-networks, keep them equally busy, and count what is saved · after: memory-and-compute-budget
- architecture-comparison: compare two architectures at equal size, data and tuning, on small tasks and on text · after: selective-state-spaces, fair-baselines, perplexity

## 4 — Diffusion language models
kind: crossing
needs: language-models/2, generative/3
goal: train a language model that fills in tokens in any order, sample from it in few steps, and compare it fairly with one that writes from left to right.
read: Austin 2021, Structured Denoising Diffusion Models in Discrete State-Spaces; Lou 2023, Discrete Diffusion Modeling by Estimating the Ratios of the Data Distribution; Sahoo 2024, Simple and Effective Masked Diffusion Language Models; Nie 2025, Large Language Diffusion Models; Arriola 2025, Block Diffusion; Ni 2026, The Flexibility Trap; Li 2025, A Survey on Diffusion Language Models.

Open questions: whether free order is a gain or a burden; quality with truly few steps; training with rewards when the probability of an answer can only be bounded.

### discrete-diffusion — Diffusion on tokens
goal: define noise for words, and train a model to undo it.
train: by hand on a vocabulary of three; in code, a loss checked against exact numbers; on the GPU, a small model on characters.
- discrete-noising-process: define jumps to a mask or to random tokens, and compute the state at any time in one step · after: forward-noising-process
- masked-diffusion-loss: derive the weighted fill-in loss as a bound on the likelihood, and train with it · after: discrete-noising-process, evidence-lower-bound, masked-language-models
- unmasking-samplers: choose which tokens to fix first and how many at a time, and measure errors from fixing too many · after: masked-diffusion-loss, masked-token-generation

### diffusion-versus-autoregression — Diffusion against left to right
goal: join both ways of writing, and compare them without a trick.
train: on the GPU at equal tokens and equal time; a written critique of a claimed speed-up.
- block-diffusion: write block after block, with diffusion inside a block and a cache for the past · after: unmasking-samplers, key-value-cache
- likelihood-bounds-for-diffusion-text: estimate the bound for a given answer, and find how noisy and how loose it is · after: masked-diffusion-loss, sequence-log-probability
- speed-versus-quality-evaluation: draw quality against time for both kinds of model, and find the metric that a trick can fool · after: block-diffusion, small-gpt, fair-baselines
