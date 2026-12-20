# Awesome Efficient Looped Transformers

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

A reading list on making looped Transformers cheap to train, store and run. A looped (recurrent-depth, weight-tied, recursive) Transformer reuses the same block several times in one forward pass. That saves parameters, but every extra loop costs latency, FLOPs and KV-cache memory. The papers here measure that cost or reduce it. 🌟 marks a public implementation (code or released weights).

<!-- ## Scope

**Included.** Work on a model that reuses a learned block across depth, where the main contribution is about efficiency:

- inference speed: early exit, token-level depth, parallel loops, speculative decoding, serving;
- memory: KV-cache sharing and compression across loops;
- model size: weight sharing, looped MoE, retrofitting pretrained models into loops, quantization and pruning;
- training cost: truncated or implicit gradients, cheaper recipes;
- accounting: scaling laws, matched-budget comparisons, and negative results on whether looping pays for itself.

**Not included.** Looped models studied only for expressivity, generalization or interpretability; agent loops; repeated full-model calls; diffusion sampling steps by themselves; general LLM efficiency work that does not involve a reused block. -->

## Trends in the collection

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/trends-dark.svg">
  <img src="assets/trends-light.svg" alt="Charts of papers by month, papers by topic, and recurring terms in paper titles" width="840">
</picture>

## Browse by topic

<!-- BEGIN:papers -->
**330 papers** · 140 with public code · latest entry 2026-12-17

| Topic | Papers | What it covers |
|:--|--:|:--|
| [Foundations and Backbone Models](#foundations-and-backbone-models) | 14 | The looped models and halting mechanisms that the efficiency work below builds on or accelerates. |
| [Scaling Laws and Cost Analysis](#scaling-laws-and-cost-analysis) | 22 | What a loop costs and what it buys: iso-parameter, iso-depth and iso-FLOP comparisons, scaling laws, and negative results. |
| [Parameter-Efficient Looped Architectures](#parameter-efficient-looped-architectures) | 47 | Architectures that trade unique parameters for reused computation, including looped MoE and partial or relaxed sharing. |
| [Retrofitting and Compressing Pretrained Models](#retrofitting-and-compressing-pretrained-models) | 25 | Turning a pretrained untied model into a looped one, to shrink it or to give it adjustable depth. |
| [Efficient Training](#efficient-training) | 21 | Cheaper gradients, shorter schedules and training systems for looped and implicit models. |
| [Adaptive Depth and Early Exit](#adaptive-depth-and-early-exit) | 41 | Spending fewer loops on easy inputs or tokens: halting, exit gates, token-level routing and elastic depth. |
| [Parallel Loops and Speculative Decoding](#parallel-loops-and-speculative-decoding) | 25 | Removing the latency of sequential loops: cross-loop parallelism and drafting with shallow passes of the looped model itself. |
| [KV Cache and Memory](#kv-cache-and-memory) | 26 | Stopping the KV cache from growing with the loop count: sharing, compressing or quantizing per-loop keys and values. |
| [Quantization, Pruning and Edge Deployment](#quantization-pruning-and-edge-deployment) | 19 | Compressing a model whose errors feed back into itself, and running looped models on phones and NPUs. |
| [Serving Systems](#serving-systems) | 5 | Batching, scheduling and measuring looped models in a serving engine. |
| [Beyond Language: Vision, Diffusion, Speech and Embodied](#beyond-language-vision-diffusion-speech-and-embodied) | 85 | Efficiency-motivated looped models outside text. |

## 🔥 Must-Read

- 🌟Universal Transformers, *ICLR 2019* [[arXiv 2018.07.10](https://arxiv.org/abs/1807.03819)] [[GitHub](https://github.com/tensorflow/tensor2tensor)]

- 🌟Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach, *NeurIPS 2025* [[arXiv 2025.02.07](https://arxiv.org/abs/2502.05171)] [[GitHub](https://github.com/seal-rg/recurrent-pretraining)] [[Hugging Face](https://huggingface.co/tomg-group-umd/huginn-0125)]

- 🌟Scaling Latent Reasoning via Looped Language Models [[arXiv 2025.10.29](https://arxiv.org/abs/2510.25741)] [[Hugging Face](https://huggingface.co/ByteDance/Ouro-1.4B)]

- 🌟LoopMax: Aggressive Speculative Decoding for Looped Transformers [[arXiv 2026.12.07](https://arxiv.org/abs/2612.11533)] [[GitHub](https://github.com/haiquanlu/LoopMax)] [[Hugging Face](https://huggingface.co/collections/haiquanlu/loopmax)]

- 🌟LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation, *ICLR 2026* [[arXiv 2026.02.11](https://arxiv.org/abs/2602.11451)] [[GitHub](https://github.com/armenjeddi/loopformer)]

- 🌟Improving Test-Time Scaling with Adaptive Looped Transformers [[arXiv 2026.09.28](https://arxiv.org/abs/2609.35748)] [[GitHub](https://github.com/thu-nics/TaH)]

- 🌟Towards Looped Models Done Right, Part II: Rethinking at Fixed Points [[arXiv 2026.10.05](https://arxiv.org/abs/2610.06833)] [[GitHub](https://github.com/ifm-ai/xllm-loop)]

- 🌟BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing [[arXiv 2026.10.22](https://arxiv.org/abs/2610.31633)] [[GitHub](https://github.com/sandyresearch/parcae)]

## Foundations and Backbone Models

The looped models and halting mechanisms that the efficiency work below builds on or accelerates.

- 🌟Inkling 2 Mini (with the variable-loop TML-d24-varloop-research) [[Release post 2026.11.20](https://thinkingmachines.ai/news/inkling-2-mini/)] [[Hugging Face](https://huggingface.co/thinkingmachines/Inkling-2-Mini)]

- 🌟Dory1.0-4B: A Looped Normalized-GPT [[arXiv 2026.11.02](https://arxiv.org/abs/2611.03998)] [[Hugging Face](https://huggingface.co/collections/nvidia/nemotron-labs-dory)]

- 🌟Think Twice: The Metis-1.6 Technical Report [[arXiv 2026.10.27](https://arxiv.org/abs/2610.37903)] [[Hugging Face](https://huggingface.co/Lernex)]

- Mimir: A Sub-2B Hierarchical Reasoning Model Trained on Permissible Data Punches Above Its Weight Class [[arXiv 2026.08.13](https://arxiv.org/abs/2608.13517)]

- 🌟Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model [[arXiv 2026.07.24](https://arxiv.org/abs/2607.22083)] [[Hugging Face](https://huggingface.co/Nanbeige/Nanbeige4.2-3B)]

- 🌟Scaling Latent Reasoning via Looped Language Models [[arXiv 2025.10.29](https://arxiv.org/abs/2510.25741)] [[Hugging Face](https://huggingface.co/ByteDance/Ouro-1.4B)]

- 🌟Less is More: Recursive Reasoning with Tiny Networks [[arXiv 2025.10.06](https://arxiv.org/abs/2510.04871)] [[GitHub](https://github.com/SamsungSAILMontreal/TinyRecursiveModels)]

- 🌟Hierarchical Reasoning Model [[arXiv 2025.06.26](https://arxiv.org/abs/2506.21734)] [[GitHub](https://github.com/sapientinc/HRM)]

- Reasoning with Latent Thoughts: On the Power of Looped Transformers, *ICLR 2025* [[arXiv 2025.02.24](https://arxiv.org/abs/2502.17416)]

- 🌟Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach, *NeurIPS 2025* [[arXiv 2025.02.07](https://arxiv.org/abs/2502.05171)] [[GitHub](https://github.com/seal-rg/recurrent-pretraining)] [[Hugging Face](https://huggingface.co/tomg-group-umd/huginn-0125)]

- 🌟Looped Transformers are Better at Learning Learning Algorithms, *ICLR 2024* [[arXiv 2023.11.21](https://arxiv.org/abs/2311.12424)] [[GitHub](https://github.com/Leiay/looped_transformer)]

- 🌟ALBERT: A Lite BERT for Self-supervised Learning of Language Representations, *ICLR 2020* [[arXiv 2019.09.26](https://arxiv.org/abs/1909.11942)] [[GitHub](https://github.com/google-research/ALBERT)]

- 🌟Deep Equilibrium Models, *NeurIPS 2019* [[arXiv 2019.09.03](https://arxiv.org/abs/1909.01377)] [[GitHub](https://github.com/locuslab/deq)]

- 🌟Universal Transformers, *ICLR 2019* [[arXiv 2018.07.10](https://arxiv.org/abs/1807.03819)] [[GitHub](https://github.com/tensorflow/tensor2tensor)]

## Scaling Laws and Cost Analysis

What a loop costs and what it buys: iso-parameter, iso-depth and iso-FLOP comparisons, scaling laws, and negative results.

- Do Loops Count as Reasoning Steps? On the Nature of Recurrence in Pretrained Looped Language Models [[arXiv 2026.12.15](https://arxiv.org/abs/2612.25599)]

- 🌟Looped Transformers: From Parameter Efficiency to Inference-Time Scaling [[arXiv 2026.12.14](https://arxiv.org/abs/2612.21644)] [[GitHub](https://github.com/Mrkkew/Awesome-Loop-Transformers)]

- Scaling Looped Language Models: Regularization and Efficiency in Depth [[arXiv 2026.12.08](https://arxiv.org/abs/2612.13385)]

- Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models [[arXiv 2026.12.02](https://arxiv.org/abs/2612.04683)]

- 🌟Recurloop Transformer: Superposition Across Depth and Tokens [[arXiv 2026.12.02](https://arxiv.org/abs/2612.03907)] [[GitHub](https://github.com/zgcagi/Recurloop)] [[Hugging Face](https://huggingface.co/zgcagi/Recurloop-1.3B)]

- Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals [[arXiv 2026.11.26](https://arxiv.org/abs/2611.36567)]

- 🌟Looped Transformers: Architecture, Training, and Inference [[arXiv 2026.11.26](https://arxiv.org/abs/2611.35712)] [[GitHub](https://github.com/ngocdaobao/A-Literature-Review-of-Looped-Transformers)]

- 🌟LoopTitan: What Does Parameter Revisit Buy a Mixture-of-Experts? [[arXiv 2026.11.25](https://arxiv.org/abs/2611.34821)] [[GitHub](https://github.com/datamllab/LoopTitan)] [[Hugging Face](https://huggingface.co/NaturalScale)]

- 🌟Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation [[arXiv 2026.11.25](https://arxiv.org/abs/2611.34276)] [[GitHub](https://github.com/lxi01766/Scaling-Looped-MoE-Language-Models-under-Matched-Budgets-Information-Flow-and-Parameter-Allocation)]

- Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining, *Second BabyLM Workshop 2026* [[arXiv 2026.11.04](https://arxiv.org/abs/2611.06206)]

- There Is No Free Loop: When Does Looping a Trained Model Pay for Its Inference Compute? [[arXiv 2026.10.30](https://arxiv.org/abs/2610.42030)]

- How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference [[arXiv 2026.10.29](https://arxiv.org/abs/2610.40325)]

- 🌟Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design [[arXiv 2026.10.16](https://arxiv.org/abs/2610.23036)] [[GitHub](https://github.com/ifm-ai/xllm-loop)]

- Scaling Laws for Looped Mixture of Experts [[arXiv 2026.09.30](https://arxiv.org/abs/2609.40316)]

- Statistical Gains from Looped Estimation under Parameter Budgets [[arXiv 2026.09.22](https://arxiv.org/abs/2609.25778)]

- 🌟How Model Growth, Recursion, and Boundary Operators Influence Scaling Exponents [[arXiv 2026.09.16](https://arxiv.org/abs/2609.19107)] [[GitHub](https://github.com/qlabs-eng/scaling-exponents)]

- SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers [[arXiv 2026.09.01](https://arxiv.org/abs/2609.01343)]

- Loop the Loopies! [[arXiv 2026.07.17](https://arxiv.org/abs/2607.16051)]

- 🌟How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models [[arXiv 2026.04.22](https://arxiv.org/abs/2604.21106)] [[GitHub](https://github.com/kschwethelm/looped-lm-scaling)]

- 🌟Parcae: Scaling Laws For Stable Looped Language Models, *LIT Workshop @ ICLR 2026* [[arXiv 2026.04.14](https://arxiv.org/abs/2604.12946)] [[GitHub](https://github.com/sandyresearch/parcae)]

- 🌟Tiny Autoregressive Recursive Models [[arXiv 2026.03.09](https://arxiv.org/abs/2603.08082)] [[GitHub](https://github.com/pauliusrauba/autoregressive-TRM)]

- Recursive Inference Scaling: A Winning Path to Scalable Inference in Language and Multimodal Systems [[arXiv 2025.02.11](https://arxiv.org/abs/2502.07503)]

## Parameter-Efficient Looped Architectures

Architectures that trade unique parameters for reused computation, including looped MoE and partial or relaxed sharing.

- HelixLoop: Scaling Looped Transformers with Loop Transition Blocks [[arXiv 2026.12.15](https://arxiv.org/abs/2612.24497)]

- Orthogonal Looped Transformer [[arXiv 2026.12.15](https://arxiv.org/abs/2612.24410)]

- Graph-Looped Transformer [[arXiv 2026.12.15](https://arxiv.org/abs/2612.23876)]

- DeltaLoop: Controlling Residual Writes in Looped Transformers [[arXiv 2026.12.14](https://arxiv.org/abs/2612.22671)]

- Loop2Vec: Depth-Recurrent LLMs as Reasoning Retrievers [[arXiv 2026.12.04](https://arxiv.org/abs/2612.07682)]

- 🌟Mixture-of-Loops Transformer [[arXiv 2026.11.25](https://arxiv.org/abs/2611.34923)] [[GitHub](https://github.com/hustvl/MoLT)]

- DuoMI: Dual Mutual Information Regularization for Expert Reuse in Looped Transformers [[arXiv 2026.11.25](https://arxiv.org/abs/2611.33952)]

- 🌟Loopback Transformer: Towards a Unified View of Residual Looped Transformers [[arXiv 2026.11.04](https://arxiv.org/abs/2611.07226)] [[GitHub](https://github.com/yancyou/Loopback)]

- 🌟ARLoop: Fully-Open Pre-trained Looped Transformers with Attention Residuals [[arXiv 2026.11.03](https://arxiv.org/abs/2611.05234)] [[GitHub](https://github.com/OSU-NLP-Group/ARLoop)]

- Asymmetric Looped Transformers: Fixed Global Representations for an Iterative Decoder [[arXiv 2026.10.20](https://arxiv.org/abs/2610.28489)]

- Meta Expert: Cross-Layer Expert Sharing for Storage- and Retrieval-Efficient MoE [[arXiv 2026.10.20](https://arxiv.org/abs/2610.27598)]

- Block Recursive Transformers for Structured Parameter Sharing, *Findings of EMNLP 2026* [[arXiv 2026.10.18](https://arxiv.org/abs/2610.24998)]

- 🌟LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation [[arXiv 2026.10.14](https://arxiv.org/abs/2610.19975)] [[GitHub](https://github.com/lcqysl/LatentLoop)]

- From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers [[arXiv 2026.10.08](https://arxiv.org/abs/2610.11472)]

- 🌟Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts [[arXiv 2026.10.01](https://arxiv.org/abs/2610.01153)] [[GitHub](https://github.com/hed-ucas/LOOM)]

- Random Recursive Models [[arXiv 2026.09.30](https://arxiv.org/abs/2610.00541)]

- 🌟How to Loop MoE: Flatten the Experts, Untie the Attention [[arXiv 2026.09.28](https://arxiv.org/abs/2609.35751)] [[GitHub](https://github.com/SR-A-W/how-to-loop-moe)]

- 🌟Looped GPT-BERT: Trading Parameters for Computation in Small Language Modeling, *Second BabyLM Workshop 2026* [[arXiv 2026.09.09](https://arxiv.org/abs/2609.09691)] [[GitHub](https://github.com/Survivor613/BabyLM-2026)] [[Hugging Face](https://huggingface.co/Survivor613/BabyLM2026-Strict-Small-looped_GPT-BERT)]

- 🌟Squeezing More from Limited Data with Recursive Transformers [[arXiv 2026.08.27](https://arxiv.org/abs/2608.26973)] [[GitHub](https://github.com/serdardoesml/recursive-lm)]

- Allocating Recurrent Compute in Looped Language Models [[arXiv 2026.08.18](https://arxiv.org/abs/2608.18230)]

- 🌟Gated Recurrent Transformers: Expressive Depth through Recurrent Modulation [[arXiv 2026.08.15](https://arxiv.org/abs/2608.15062)] [[GitHub](https://github.com/Amr-Hegazy1/gated-recurrent-transformer)] [[Hugging Face](https://huggingface.co/collections/Amr-Hegazy/gated-recurrent-transformer-grt)]

- 🌟Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers [[arXiv 2026.06.30](https://arxiv.org/abs/2606.31779)] [[GitHub](https://github.com/yingfan-bot/lotus)]

- LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling [[arXiv 2026.06.03](https://arxiv.org/abs/2606.04438)]

- 🌟CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability [[arXiv 2026.05.31](https://arxiv.org/abs/2606.01495)] [[GitHub](https://github.com/ccapps42/CART)]

- A Dual-Path Architecture for Scaling Compute and Capacity in LLMs [[arXiv 2026.05.28](https://arxiv.org/abs/2605.30202)]

- 🌟LT2: Linear-Time Looped Transformers [[arXiv 2026.05.20](https://arxiv.org/abs/2605.20670)] [[GitHub](https://github.com/chili-lab/LT2)] [[Hugging Face](https://huggingface.co/chili-lab/Ouro-hybrid-1.4B)]

- 🌟HRM-Text: Efficient Pretraining Beyond Scaling [[arXiv 2026.05.20](https://arxiv.org/abs/2605.20613)] [[GitHub](https://github.com/sapientinc/HRM-Text)] [[Hugging Face](https://huggingface.co/sapientinc/HRM-Text-1B)]

- 🌟Sparse Layers are Critical to Scaling Looped Language Models [[arXiv 2026.05.09](https://arxiv.org/abs/2605.09165)] [[GitHub](https://github.com/ml-ryanlee/looped-moe-scaling)]

- Hyperloop Transformers [[arXiv 2026.04.23](https://arxiv.org/abs/2604.21254)]

- 🌟Ouroboros: Dynamic Weight Generation for Recursive Transformers via Input-Conditioned LoRA Modulation [[arXiv 2026.04.02](https://arxiv.org/abs/2604.02051)] [[GitHub](https://github.com/RightNow-AI/ouroboros)]

- 🌟Parameter-Efficient Quality Estimation via Frozen Recursive Models, *LowResLM @ EACL 2026* [[arXiv 2026.03.15](https://arxiv.org/abs/2603.14593)] [[GitHub](https://github.com/surrey-nlp/TRMQE)]

- SCORE: Replacing Layer Stacking with Contractive Recurrent Depth [[arXiv 2026.03.11](https://arxiv.org/abs/2603.10544)]

- SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion [[arXiv 2026.02.12](https://arxiv.org/abs/2602.11698)]

- Depth-Recurrent Attention Mixture (Dreamer): Giving Latent Reasoning the Attention it Deserves, *NeurIPS 2026* [[arXiv 2026.01.29](https://arxiv.org/abs/2601.21582)]

- 🌟Improving Recursive Transformers with Mixture of LoRAs [[arXiv 2025.12.14](https://arxiv.org/abs/2512.12880)] [[Hugging Face](https://huggingface.co/collections/nlpie/modern-recursive-transformers)]

- 🌟MeSH: Memory-as-State-Highways for Recursive Transformers, *ICLR 2026* [[arXiv 2025.10.09](https://arxiv.org/abs/2510.07739)] [[GitHub](https://github.com/LivingFutureLab/MeSH)]

- 🌟RingFormer: Rethinking Recurrent Transformer with Adaptive Level Signals [[arXiv 2025.02.18](https://arxiv.org/abs/2502.13181)] [[GitHub](https://github.com/eldor-fozilov/ringformer)]

- 🌟MoEUT: Mixture-of-Experts Universal Transformers, *NeurIPS 2024* [[arXiv 2024.05.25](https://arxiv.org/abs/2405.16039)] [[GitHub](https://github.com/robertcsordas/moeut)]

- 🌟MobileLLM: Optimizing Sub-billion Parameter Language Models for On-Device Use Cases, *ICML 2024* [[arXiv 2024.02.22](https://arxiv.org/abs/2402.14905)] [[GitHub](https://github.com/facebookresearch/MobileLLM)]

- Dynamic Layer Tying for Parameter-Efficient Transformers [[arXiv 2024.01.23](https://arxiv.org/abs/2401.12819)]

- 🌟EdgeFormer: A Parameter-Efficient Transformer for On-Device Seq2seq Generation, *EMNLP 2022* [[arXiv 2022.02.16](https://arxiv.org/abs/2202.07959)] [[GitHub](https://github.com/microsoft/unilm/tree/master/edgelm)]

- 🌟Sliced Recursive Transformer, *ECCV 2022* [[arXiv 2021.11.09](https://arxiv.org/abs/2111.05297)] [[GitHub](https://github.com/szq0214/SReT)]

- Recurrent multiple shared layers in Depth for Neural Machine Translation [[arXiv 2021.08.23](https://arxiv.org/abs/2108.10417)]

- Go Wider Instead of Deeper, *AAAI 2022* [[arXiv 2021.07.25](https://arxiv.org/abs/2107.11817)]

- 🌟Lessons on Parameter Sharing across Layers in Transformers, *Fourth Workshop on Simple and Efficient Natural Language Processing (SustaiNLP) 2023* [[arXiv 2021.04.13](https://arxiv.org/abs/2104.06022)] [[GitHub](https://github.com/takase/share_layer_params)]

- 🌟Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers, *Findings of EMNLP 2021* [[arXiv 2021.01.01](https://arxiv.org/abs/2101.00234)] [[GitHub](https://github.com/machelreid/subformer)]

- Recurrent Stacking of Layers for Compact Neural Machine Translation Models, *AAAI 2019* [[arXiv 2018.07.14](https://arxiv.org/abs/1807.05353)]

## Retrofitting and Compressing Pretrained Models

Turning a pretrained untied model into a looped one, to shrink it or to give it adjustable depth.

- Beyond Reweighting: Architectural Post-Training for Reasoning LLMs [[arXiv 2026.12.01](https://arxiv.org/abs/2612.02014)]

- 🌟Evolving Loop Programs: Discovering How Frozen Transformers Should Loop [[arXiv 2026.11.30](https://arxiv.org/abs/2611.41108)] [[GitHub](https://github.com/vibe-hust/elp_code)]

- Language Models Can Manufacture and Scale Looped Transformers via Weight Rewriting [[arXiv 2026.11.27](https://arxiv.org/abs/2611.38273)]

- 🌟Unlocking the Power of Loops in Pretrained LLMs with Loop Residuals [[arXiv 2026.11.23](https://arxiv.org/abs/2611.31094)] [[GitHub](https://github.com/NUS-HPC-AI-Lab/LoopRes)]

- Bridging Teacher-Student Capability Gaps with Recurrent Computation [[arXiv 2026.11.21](https://arxiv.org/abs/2611.28603)]

- 🌟Folding Language Models into Themselves [[arXiv 2026.11.13](https://arxiv.org/abs/2611.18113)] [[GitHub](https://github.com/myboker/concertina)]

- Extending Reasoning in Typed Decision Models via Looping [[arXiv 2026.11.05](https://arxiv.org/abs/2611.07736)]

- 🌟Accordion: Elastic-Depth Inference via Fixed-Prefix Layer Looping [[arXiv 2026.10.23](https://arxiv.org/abs/2610.32492)] [[GitHub](https://github.com/btzyd/Accordion-Loop)] [[Hugging Face](https://huggingface.co/collections/btzyd/accordion)]

- UpLoop: Upcycling Large Language Models with Gated Loop [[arXiv 2026.10.18](https://arxiv.org/abs/2610.25004)]

- Retrofitting Recurrent Vision-Language Models from Pretrained Backbones [[arXiv 2026.10.15](https://arxiv.org/abs/2610.22075)]

- MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models [[arXiv 2026.09.27](https://arxiv.org/abs/2610.08830)]

- 🌟Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets [[arXiv 2026.07.31](https://arxiv.org/abs/2608.11233)] [[GitHub](https://github.com/mshapiro123/recurrent-qwen-svgd)]

- CHERRY: Compressed Hierarchical Experts with Recurrent Representational Yield [[arXiv 2026.06.30](https://arxiv.org/abs/2606.31796)]

- 🌟Skip a Layer or Loop It? Learning Program-of-Layers in LLMs, *ICML 2026* [[arXiv 2026.06.04](https://arxiv.org/abs/2606.06574)] [[GitHub](https://github.com/tianyi-lab/PoLar)]

- Training-Free Looped Transformers [[arXiv 2026.05.22](https://arxiv.org/abs/2605.23872)]

- 🌟LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models [[arXiv 2026.05.10](https://arxiv.org/abs/2605.11011)] [[GitHub](https://github.com/Thrillcrazyer/LoopUS)] [[Hugging Face](https://huggingface.co/Thrillcrazyer/Qwen3_1.7B_LoopUS)]

- 🌟Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models, *ICML 2026* [[arXiv 2026.05.07](https://arxiv.org/abs/2605.06510)] [[GitHub](https://github.com/amirbalef/is_one_layer_enough)]

- Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models [[arXiv 2026.02.09](https://arxiv.org/abs/2602.09080)]

- 🌟Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence [[arXiv 2025.11.10](https://arxiv.org/abs/2511.07384)] [[GitHub](https://github.com/mcleish7/retrofitting-recurrence)] [[Hugging Face](https://huggingface.co/collections/tomg-group-umd/retrofitting-recurrence)]

- Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs [[arXiv 2025.07.10](https://arxiv.org/abs/2507.07996)]

- DeltaLLM: Compress LLMs with Low-Rank Deltas between Shared Weights [[arXiv 2025.01.30](https://arxiv.org/abs/2501.18596)]

- FlexiGPT: Pruning and Extending Large Language Models with Low-Rank Weight Sharing, *NAACL 2025* [[arXiv 2025.01.24](https://arxiv.org/abs/2501.14713)]

- Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA, *ICLR 2025* [[arXiv 2024.10.28](https://arxiv.org/abs/2410.20672)]

- FoldGPT: Simple and Effective Large Language Model Compression Scheme [[arXiv 2024.07.01](https://arxiv.org/abs/2407.00928)]

- 🌟MiniALBERT: Model Distillation via Parameter-Efficient Recursive Transformers [[arXiv 2022.10.12](https://arxiv.org/abs/2210.06425)] [[GitHub](https://github.com/nlpie-research/MiniALBERT)] [[Hugging Face](https://huggingface.co/nlpie)]

## Efficient Training

Cheaper gradients, shorter schedules and training systems for looped and implicit models.

- Adaptive Supervision Helps Tiny Recursive Models Learn Better [[arXiv 2026.12.11](https://arxiv.org/abs/2612.19383)]

- 🌟Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models [[arXiv 2026.12.02](https://arxiv.org/abs/2612.03067)] [[GitHub](https://github.com/DocZbs/ShallowTraining)]

- 🌟How to build and train your recurrent-depth model: A fixed-point perspective [[arXiv 2026.11.23](https://arxiv.org/abs/2611.31513)] [[GitHub](https://github.com/tmpethick/sparrow)]

- A Pipeline-Parallel System for Depth-Recurrent Models [[arXiv 2026.11.23](https://arxiv.org/abs/2611.30581)]

- UpLoop: Training Looped Transformers via Upcycling at No Extra Pretraining Compute [[arXiv 2026.10.30](https://arxiv.org/abs/2610.41720)]

- Deeper Backpropagation or More Updates? Training Looped Language Models Across Budgets [[arXiv 2026.10.28](https://arxiv.org/abs/2610.38422)]

- ScaleRLT: Exact Log-Probabilities and Fast Deferred Rollouts for Reinforcement Learning on Looped Transformers [[arXiv 2026.10.25](https://arxiv.org/abs/2610.34427)]

- 🌟How Much Gradient Does Truncated Backprop Lose in Looped Transformers? [[arXiv 2026.10.20](https://arxiv.org/abs/2610.28871)] [[GitHub](https://github.com/Aur-Shalev-Merin/lost-gradient-looped-transformers)]

- 🌟Truncate or Not? A Scaling Study of Looped Transformers with Truncated Backpropagation [[arXiv 2026.10.19](https://arxiv.org/abs/2610.26030)] [[GitHub](https://github.com/xjxyys/Truncate-or-Not)]

- Adaptive-Depth Is a Finishing Stage, *AXIOM Workshop @ NeurIPS 2026* [[arXiv 2026.10.09](https://arxiv.org/abs/2610.14252)]

- 🌟Towards Looped Models Done Right, Part II: Rethinking at Fixed Points [[arXiv 2026.10.05](https://arxiv.org/abs/2610.06833)] [[GitHub](https://github.com/ifm-ai/xllm-loop)]

- 🌟Closing the Loop: Practical Training Recipes for Looped Language Models [[arXiv 2026.09.30](https://arxiv.org/abs/2610.00673)] [[GitHub](https://github.com/ai-forever/OrbitLM)] [[Hugging Face](https://huggingface.co/ai-forever/OrbitLM-1.8B-Thinking)]

- Forward-Free Diffusion Language Models with BPTT-Free Looped Refinement [[arXiv 2026.06.06](https://arxiv.org/abs/2606.08357)]

- 🌟Solve the Loop: Attractor Models for Language and Reasoning, *FoGen Workshop @ ICML 2026* [[arXiv 2026.05.12](https://arxiv.org/abs/2605.12466)] [[GitHub](https://github.com/jacobfa/Attractor)] [[Hugging Face](https://huggingface.co/jacobfa1/attractor-770m)]

- LASER: Low-Rank Activation SVD for Efficient Recursion, *LIT Workshop @ ICLR 2026* [[arXiv 2026.04.19](https://arxiv.org/abs/2604.17224)]

- LoopRPT: Reinforcement Pre-Training for Looped Language Models [[arXiv 2026.03.20](https://arxiv.org/abs/2603.19714)]

- 🌟Consistency Deep Equilibrium Models [[arXiv 2026.02.03](https://arxiv.org/abs/2602.03024)] [[GitHub](https://github.com/landrarwolf/CDEQ)]

- 🌟Accelerating Training Speed of Tiny Recursive Models with Curriculum Guided Adaptive Recursion [[arXiv 2025.11.11](https://arxiv.org/abs/2511.08653)] [[GitHub](https://github.com/Kaleemullahqasim/CGAR)] [[Hugging Face](https://huggingface.co/Kaleemullah/trm-cgar-sudoku)]

- 🌟TorchDEQ: A Library for Deep Equilibrium Models [[arXiv 2023.10.28](https://arxiv.org/abs/2310.18605)] [[GitHub](https://github.com/locuslab/torchdeq)]

- 🌟On Training Implicit Models, *NeurIPS 2021* [[arXiv 2021.11.09](https://arxiv.org/abs/2111.05177)] [[GitHub](https://github.com/Gsunshine/phantom_grad)]

- 🌟Stabilizing Equilibrium Models by Jacobian Regularization, *ICML 2021* [[arXiv 2021.06.28](https://arxiv.org/abs/2106.14342)] [[GitHub](https://github.com/locuslab/deq)]

## Adaptive Depth and Early Exit

Spending fewer loops on easy inputs or tokens: halting, exit gates, token-level routing and elastic depth.

- 🌟Direct Mixture Optimization: Your Looped Language Model is Secretly a Finite Mixture Model [[arXiv 2026.12.09](https://arxiv.org/abs/2612.14712)] [[GitHub](https://github.com/weizq7/dmo)]

- EvoReasoner: Geometry Guided Expert Specialization for Recursive Reasoning [[arXiv 2026.12.03](https://arxiv.org/abs/2612.04990)]

- Mixture of Looped Modalities [[arXiv 2026.11.30](https://arxiv.org/abs/2611.41582)]

- Towards One-Loop Inference for Looped Language Models [[arXiv 2026.11.27](https://arxiv.org/abs/2611.37142)]

- FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models [[arXiv 2026.11.25](https://arxiv.org/abs/2611.34492)]

- Practice Makes Fluent: Learning to Use Earlier Predictions in Looped Models [[arXiv 2026.11.25](https://arxiv.org/abs/2611.33722)]

- SwiftLoop: Selective Refinement for Adaptive Implicit Reasoning in Looped Transformers [[arXiv 2026.11.23](https://arxiv.org/abs/2611.31481)]

- 🌟Loop-Count Schedules in Looped Transformers: An Empirical Study [[arXiv 2026.11.22](https://arxiv.org/abs/2611.29704)] [[GitHub](https://github.com/kvoyager/gatedloop-transformer)]

- Energy-Based Reasoners: Your Recurrent Reasoner Should Be an Energy-Based Model [[arXiv 2026.11.06](https://arxiv.org/abs/2611.08977)]

- 🌟When Does Adaptive Halting Win? Selection Rules Matter in Looped Language Models [[arXiv 2026.11.02](https://arxiv.org/abs/2611.02333)] [[GitHub](https://github.com/lonewolf15116/lookahead-halting)]

- One Model, Two Paths: Balancing Single-Pass and Looped Performance in Language Models [[arXiv 2026.10.24](https://arxiv.org/abs/2610.33517)]

- Do Halting Heads Really Save Compute in Looped Language Models? [[arXiv 2026.10.23](https://arxiv.org/abs/2610.32246)]

- 🌟Spherical Fixed-Point Reasoners: Adaptive Loop Halting on the Hypersphere [[arXiv 2026.10.19](https://arxiv.org/abs/2610.25646)] [[GitHub](https://github.com/arberzela/sfprm)]

- 🌟LEV: Thinking Fast and Deep with Looped Decision Models [[arXiv 2026.10.14](https://arxiv.org/abs/2610.20951)] [[GitHub](https://github.com/OpenLAIR/lev)] [[Hugging Face](https://huggingface.co/collections/songdj/lev)]

- Input-Conditioned Search for Efficient Test-Time Scaling of Recursive Reasoners [[arXiv 2026.10.13](https://arxiv.org/abs/2610.18547)]

- 🌟Looped Reasoning Finishes Earlier Than You Think [[arXiv 2026.10.13](https://arxiv.org/abs/2610.18174)] [[GitHub](https://github.com/camail-official/Quotient_Recurrent_Reasoner_QRR)]

- One Model to Loop Them All: Elastic Latent Recurrence for Language Models [[arXiv 2026.10.08](https://arxiv.org/abs/2610.12582)]

- Enabling Dynamic Computation in Looped LMs [[arXiv 2026.10.06](https://arxiv.org/abs/2610.09013)]

- Scheduling Recursive Reasoning in Looped Transformers [[arXiv 2026.09.29](https://arxiv.org/abs/2609.36653)]

- 🌟Improving Test-Time Scaling with Adaptive Looped Transformers [[arXiv 2026.09.28](https://arxiv.org/abs/2609.35748)] [[GitHub](https://github.com/thu-nics/TaH)]

- 🌟T-LoopFormer: Token-Level Elastic-Depth Looped Transformers with Dynamic Routing [[arXiv 2026.09.14](https://arxiv.org/abs/2609.15160)] [[GitHub](https://github.com/YuMingQian1234/T-LoopFormer)]

- 🌟RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory [[arXiv 2026.09.03](https://arxiv.org/abs/2609.03379)] [[GitHub](https://github.com/JensenYX/RecurTrace)]

- 🌟Per-Token Fixed-Point Convergence in Depth-Recurrent Transformers [[arXiv 2026.07.15](https://arxiv.org/abs/2607.14427)] [[GitHub](https://github.com/jlognn/depth-recurrent-convergence)]

- Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts [[arXiv 2026.07.08](https://arxiv.org/abs/2607.20519)]

- Polymorphic Universal Transformer [[ACL 2026 2026.07.02](https://aclanthology.org/2026.acl-long.1809/)]

- 🌟Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping, *NeurIPS 2026* [[arXiv 2026.06.29](https://arxiv.org/abs/2606.29983)] [[GitHub](https://github.com/Hsun-Yu/looped_stopping)]

- 🌟Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers [[arXiv 2026.06.16](https://arxiv.org/abs/2606.18206)] [[GitHub](https://github.com/nilskiKonjIzDunava/fprm)] [[Hugging Face](https://huggingface.co/fixed-point-reasoners/fprm)]

- Adaptive Loops and Memory in Transformers: Think Harder or Know More?, *LIT Workshop @ ICLR 2026* [[arXiv 2026.03.09](https://arxiv.org/abs/2603.08391)]

- PonderLM-3: Adaptive Token-Wise Pondering with Differentiable Masking [[arXiv 2026.03.02](https://arxiv.org/abs/2603.02023)]

- AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth [[arXiv 2026.03.02](https://arxiv.org/abs/2603.01914)]

- 🌟LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation, *ICLR 2026* [[arXiv 2026.02.11](https://arxiv.org/abs/2602.11451)] [[GitHub](https://github.com/armenjeddi/loopformer)]

- 🌟Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning, *ICML 2026* [[arXiv 2025.11.11](https://arxiv.org/abs/2511.08577)] [[GitHub](https://github.com/thu-nics/TaH)]

- Two-Scale Latent Dynamics for Recurrent-Depth Transformers [[arXiv 2025.09.27](https://arxiv.org/abs/2509.23314)]

- 🌟Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation, *NeurIPS 2025* [[arXiv 2025.07.14](https://arxiv.org/abs/2507.10524)] [[GitHub](https://github.com/raymin0223/mixture_of_recursions)]

- Inner Thinking Transformer: Leveraging Dynamic Depth Scaling to Foster Adaptive Internal Thinking [[arXiv 2025.02.19](https://arxiv.org/abs/2502.13842)]

- 🌟Investigating Recurrent Transformers with Dynamic Halt [[arXiv 2024.02.01](https://arxiv.org/abs/2402.00976)] [[GitHub](https://github.com/JRC1995/InvestigatingRecurrentTransformers)]

- Boosting Inference Efficiency: Unleashing the Power of Parameter-Shared Pre-trained Language Models, *Findings of EMNLP 2023* [[arXiv 2023.10.19](https://arxiv.org/abs/2310.12818)]

- 🌟CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference, *ICLR 2025* [[arXiv 2023.10.16](https://arxiv.org/abs/2310.10845)] [[GitHub](https://github.com/epfml/cotformer)]

- 🌟Sparse Universal Transformer, *EMNLP 2023* [[arXiv 2023.10.11](https://arxiv.org/abs/2310.07096)] [[GitHub](https://github.com/shawntan/SUT)]

- 🌟PALBERT: Teaching ALBERT to Ponder, *NeurIPS 2022* [[arXiv 2022.04.07](https://arxiv.org/abs/2204.03276)] [[GitHub](https://github.com/tinkoff-ai/palbert)]

- Elbert: Fast Albert with Confidence-Window Based Early Exit [[arXiv 2021.07.01](https://arxiv.org/abs/2107.00175)]

## Parallel Loops and Speculative Decoding

Removing the latency of sequential loops: cross-loop parallelism and drafting with shallow passes of the looped model itself.

- LoopFlash: Multi-Token Self-Drafting and History Reuse for Looped Language Models [[arXiv 2026.12.16](https://arxiv.org/abs/2612.26350)]

- When Step-Level Gains Vanish: Serving Limits of Self-Speculative Decoding and Conditional Recurrence in a Hybrid Block-Diffusion MoE [[arXiv 2026.12.12](https://arxiv.org/abs/2612.19754)]

- 🌟Coherent Parallel Drafting for Speculative Decoding in Looped Language Models [[arXiv 2026.12.11](https://arxiv.org/abs/2612.19421)] [[GitHub](https://github.com/Aliciaa-svg/coherent_parallel_drafting)]

- 🌟LoopMax: Aggressive Speculative Decoding for Looped Transformers [[arXiv 2026.12.07](https://arxiv.org/abs/2612.11533)] [[GitHub](https://github.com/haiquanlu/LoopMax)] [[Hugging Face](https://huggingface.co/collections/haiquanlu/loopmax)]

- 🌟LoopSeer: Budgeted Forest Verification for Looped Mixture-of-Experts Language Models [[arXiv 2026.12.07](https://arxiv.org/abs/2612.10513)] [[GitHub](https://github.com/Susuguro/LoopSeer)]

- LoopD: Diffusion Drafting for Looped Language Models [[arXiv 2026.12.02](https://arxiv.org/abs/2612.03418)]

- Speculative Loop: An Empirical Analysis of Draft Depth for Loop Transformers [[arXiv 2026.12.01](https://arxiv.org/abs/2612.00989)]

- 🌟Meet the Future Halfway: Foresight-Guided Speculative Decoding for Looped Transformers [[arXiv 2026.11.29](https://arxiv.org/abs/2611.40037)] [[GitHub](https://github.com/whucs21Mzy/loopahead)]

- 🌟Looped Models are Fast Multi-Token Predictors [[arXiv 2026.11.25](https://arxiv.org/abs/2611.33896)] [[GitHub](https://github.com/MisakiTaro0414/floodgates)]

- PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency [[arXiv 2026.11.23](https://arxiv.org/abs/2611.30205)]

- 🌟Late Entry in Looped Language Models [[arXiv 2026.11.18](https://arxiv.org/abs/2611.24576)] [[GitHub](https://github.com/Xalp/LateComer)] [[Hugging Face](https://huggingface.co/collections/Xalphinions/late-entry)]

- 🌟LoopCache: Accelerating Long-Context Self-Speculative Decoding for Looped Transformers [[arXiv 2026.11.18](https://arxiv.org/abs/2611.24301)] [[GitHub](https://github.com/zZzZ9zZ9/LoopCache)]

- 🌟InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers [[arXiv 2026.11.17](https://arxiv.org/abs/2611.22426)] [[GitHub](https://github.com/thuEcstasy/InfuseLoop)]

- LoopSkim: Lossless Multi-Depth Speculative Decoding for Looped Language Models [[arXiv 2026.11.15](https://arxiv.org/abs/2611.19896)]

- LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers [[arXiv 2026.11.14](https://arxiv.org/abs/2611.19649)]

- 🌟CopyLoop: Fast Looped Transformer Decoding via Context Copying and Shallow Screening [[arXiv 2026.10.28](https://arxiv.org/abs/2610.38822)] [[GitHub](https://github.com/dualverse-ai/copyloop)]

- LoopFold: Parallelizing Recurrent Depth in Looped Transformers [[arXiv 2026.10.26](https://arxiv.org/abs/2610.35556)]

- 🌟LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models [[arXiv 2026.10.15](https://arxiv.org/abs/2610.21594)] [[GitHub](https://github.com/zixuan264/LoopAhead)]

- Decoding Looped Transformers Better for (Almost) Free [[arXiv 2026.10.01](https://arxiv.org/abs/2610.02185)]

- Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers [[arXiv 2026.09.28](https://arxiv.org/abs/2609.34538)]

- 🌟WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models [[arXiv 2026.09.19](https://arxiv.org/abs/2609.23033)] [[GitHub](https://github.com/summerbro-hhj/wavefront-decoding)]

- 🌟LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers [[arXiv 2026.09.15](https://arxiv.org/abs/2609.17184)] [[GitHub](https://github.com/kaist-flexml-lab/loopspec)]

- 🌟LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling [[arXiv 2026.06.16](https://arxiv.org/abs/2606.18023)] [[GitHub](https://github.com/CSJianYang/LoopCoder)] [[Hugging Face](https://huggingface.co/Multilingual-Multimodal-NLP/LoopCoder-V2)]

- Parallel Loop Transformer for Efficient Test-Time Computation Scaling [[arXiv 2025.10.28](https://arxiv.org/abs/2510.24824)]

- 🌟Efficient Parallel Samplers for Recurrent-Depth Models and Their Connection to Diffusion Language Models, *ICML 2026* [[arXiv 2025.10.16](https://arxiv.org/abs/2510.14961)] [[GitHub](https://github.com/seal-rg/recurrent-pretraining)]

## KV Cache and Memory

Stopping the KV cache from growing with the loop count: sharing, compressing or quantizing per-loop keys and values.

- SinkLoop: Aligned Shallow-Prefill KV Reuse for Long-Context Recurrent-Depth Language Models [[arXiv 2026.12.16](https://arxiv.org/abs/2612.26528)]

- LoopDelta: Internal Bit Allocation for Cross-Loop Residual KV Codecs [[arXiv 2026.12.14](https://arxiv.org/abs/2612.21564)]

- LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers [[arXiv 2026.12.10](https://arxiv.org/abs/2612.17080)]

- Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers [[arXiv 2026.12.08](https://arxiv.org/abs/2612.12433)]

- GALA: Global Amortized Latent Attention for KV Cache Compression [[arXiv 2026.12.06](https://arxiv.org/abs/2612.10105)]

- CED-Loop: Depth Looping for Memory-Bound Decoder Inference [[arXiv 2026.12.04](https://arxiv.org/abs/2612.07005)]

- DLA: Decomposed Latent Attention for Looped Language Models [[arXiv 2026.12.02](https://arxiv.org/abs/2612.02990)]

- 🌟Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents [[arXiv 2026.11.29](https://arxiv.org/abs/2611.39694)] [[GitHub](https://github.com/ddshif/TALA)]

- 🌟One Million Tokens in 20GB: Calibration-Free 2-Bit SRFT KV-Cache Compression for Looped MoE Inference on Apple Silicon [[arXiv 2026.11.21](https://arxiv.org/abs/2611.29092)] [[GitHub](https://github.com/aminems/inkling-1m-mlx)]

- Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models [[arXiv 2026.11.19](https://arxiv.org/abs/2611.25369)]

- Architectures and KV Replay for Depth-Recurrent Language Models [[arXiv 2026.11.14](https://arxiv.org/abs/2611.19446)]

- Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders [[arXiv 2026.11.09](https://arxiv.org/abs/2611.13378)]

- LooM: Loop-Invariant Memory for Causal Encoder-Decoder Language Models [[arXiv 2026.11.04](https://arxiv.org/abs/2611.06835)]

- 🌟LoopVQ: Sub 1-bit KV Cache Quantization for Looped Transformers [[arXiv 2026.11.03](https://arxiv.org/abs/2611.05304)] [[GitHub](https://github.com/mscheong01/LoopVQ)]

- LoopKV: Loop-Aware KV Cache Compression for Serving Looped Transformers [[arXiv 2026.11.03](https://arxiv.org/abs/2611.04137)]

- Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn [[arXiv 2026.10.30](https://arxiv.org/abs/2610.41825)]

- Recency Is the Wrong Axis: A Negative Result on Windowed Deepest-Plane KV Caching in Looped Language Models [[arXiv 2026.10.25](https://arxiv.org/abs/2610.34436)]

- LSTM-Style Looped Transformers with Shared KV Caches [[arXiv 2026.10.23](https://arxiv.org/abs/2610.33360)]

- 🌟BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing [[arXiv 2026.10.22](https://arxiv.org/abs/2610.31633)] [[GitHub](https://github.com/sandyresearch/parcae)]

- 🌟ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals [[arXiv 2026.10.07](https://arxiv.org/abs/2610.10381)] [[GitHub](https://github.com/heejunkim00/ResidualQuant)]

- Hybrid Latent Attention for Looped Language Models [[arXiv 2026.10.06](https://arxiv.org/abs/2610.07940)]

- The Surprising Effectiveness of Shared Memory in Looped Transformers [[arXiv 2026.10.01](https://arxiv.org/abs/2610.02383)]

- 🌟FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates [[arXiv 2026.09.24](https://arxiv.org/abs/2609.29812)] [[GitHub](https://github.com/Superone77/FlashLoop)]

- 🌟Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models [[arXiv 2026.09.23](https://arxiv.org/abs/2609.27373)] [[GitHub](https://github.com/tbn5pj/WISE_code)]

- Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers [[arXiv 2026.07.16](https://arxiv.org/abs/2607.15456)]

- Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models [[arXiv 2026.05.08](https://arxiv.org/abs/2605.07721)]

## Quantization, Pruning and Edge Deployment

Compressing a model whose errors feed back into itself, and running looped models on phones and NPUs.

- 🌟The Cost of Pruning Looped Language Models [[arXiv 2026.12.13](https://arxiv.org/abs/2612.20448)] [[GitHub](https://github.com/wandb/looped_language_models)]

- LoopBit: Low-Bit Looped LLMs Whose Loops Learn to Refine [[arXiv 2026.12.10](https://arxiv.org/abs/2612.15928)]

- LoopDAS: Delta-Guided Activation Sparsity for Efficient Inference in Looped Language Models [[arXiv 2026.12.09](https://arxiv.org/abs/2612.15005)]

- LoopDistill: Student-Aware Knowledge Distillation for Looped Language Models [[arXiv 2026.12.08](https://arxiv.org/abs/2612.12385)]

- LoopTransX: Lossless Acceleration of Looped Transformer Decoding on Mobile NPUs [[arXiv 2026.12.05](https://arxiv.org/abs/2612.08874)]

- LOON: Efficient Self-Speculative Decoding for Looped Language Models on Mobile NPUs [[arXiv 2026.12.03](https://arxiv.org/abs/2612.05572)]

- 🌟Intelligence per Iteration: Auditing the Inference Cost of Looped Models on Edge Devices [[arXiv 2026.11.29](https://arxiv.org/abs/2611.39471)] [[GitHub](https://github.com/stevenkolawole/firstlight)]

- 🌟LoopPrune: Recurrent Pruning for Looped Diffusion Transformers [[arXiv 2026.11.17](https://arxiv.org/abs/2611.22757)] [[GitHub](https://github.com/MAC-AutoML/LoopPrune)]

- 🌟LoopZip: Visual Token Compression for Efficient Looped Vision-Language Models [[arXiv 2026.11.17](https://arxiv.org/abs/2611.22728)] [[GitHub](https://github.com/MAC-AutoML/LoopZip)]

- 🌟LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers [[arXiv 2026.10.12](https://arxiv.org/abs/2610.16368)] [[GitHub](https://github.com/Kishon-zzx/LoopQuant)]

- RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models [[arXiv 2026.10.09](https://arxiv.org/abs/2610.13041)]

- Loopy: Low-Bit Quantization Framework for Looped Language Models [[arXiv 2026.10.04](https://arxiv.org/abs/2610.05265)]

- A Tilted Bowl Is Not a Slippery Slope: Compressing Looped Models [[arXiv 2026.09.30](https://arxiv.org/abs/2609.39277)]

- Quantizing Looped Transformers: Feedback Exposure and Calibration Blindness [[arXiv 2026.09.25](https://arxiv.org/abs/2609.30820)]

- 🌟Nanbeige4.2-3B on Apple Silicon: Fixing Deployment Bugs and Decreasing Looped Transformer Memory Overhead [[arXiv 2026.08.14](https://arxiv.org/abs/2608.13987)] [[GitHub](https://github.com/johnhalloran321/Nanbeige4.2-3B-mps-fix)]

- MergeOver: Post-Training Token Merging for Recursive Vision Transformers [[arXiv 2026.08.13](https://arxiv.org/abs/2608.13141)]

- Quantizing Recursive Reasoning Models [[arXiv 2026.06.25](https://arxiv.org/abs/2607.16237)]

- What Survives When You Compress a Recursive Reasoner for the Edge? [[arXiv 2026.06.25](https://arxiv.org/abs/2606.26488)]

- LoopQ: Quantization for Looped Language Models [[arXiv 2026.05.08](https://arxiv.org/abs/2605.16343)]

## Serving Systems

Batching, scheduling and measuring looped models in a serving engine.

- LoopServe: Efficient Serving of Looped Language Models at Loop-Step Granularity [[arXiv 2026.12.13](https://arxiv.org/abs/2612.20507)]

- MixLoop: Mixed-Depth Serving of Looped Language Models via Model-System Co-Design [[arXiv 2026.12.09](https://arxiv.org/abs/2612.15467)]

- Not All Loops Cost the Same: Phase-Dependent Depth for Serving Looped Transformers [[arXiv 2026.11.04](https://arxiv.org/abs/2611.07211)]

- What Sets the Serving Speed of Looped Language Models? Measurements and Optimizations Graded by Exactness [[arXiv 2026.11.03](https://arxiv.org/abs/2611.05150)]

- 🌟Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching [[arXiv 2026.08.10](https://arxiv.org/abs/2608.09444)] [[GitHub](https://github.com/InferMatrixLab/vllm-rlt/tree/vllm-rlt-plugin2)]

## Beyond Language: Vision, Diffusion, Speech and Embodied

Efficiency-motivated looped models outside text.

- OptLoop: Joint Step-and-Loop Allocation for Looped Diffusion Transformers [[arXiv 2026.12.17](https://arxiv.org/abs/2612.28420)]

- GenLoop: Adaptive Looped Diffusion Transformer for Video Generation [[arXiv 2026.12.17](https://arxiv.org/abs/2612.28061)]

- Don't Restart the Loop: Carrying State in Looped Diffusion Language Models [[arXiv 2026.12.15](https://arxiv.org/abs/2612.24815)]

- C-Looped-DiTs: Compressed Looped Diffusion Transformers for Efficient Text-to-Image Synthesis [[arXiv 2026.12.15](https://arxiv.org/abs/2612.23492)]

- LoopChem: Addressing Representation Alignment and Derivation-State Decay across Loops in Molecular String Generation [[arXiv 2026.12.09](https://arxiv.org/abs/2612.14519)]

- 🌟RiboLoop: A parameter-efficient and interpretable RNA foundation Model [[arXiv 2026.12.08](https://arxiv.org/abs/2612.12434)] [[GitHub](https://github.com/mbzuai-pai/RiboLoop)] [[Hugging Face](https://huggingface.co/collections/mbzuai-pai-lab/riboloop-foundation-models)]

- 🌟RecScale: Stack Less, Loop More for Parameter-Efficient Scaling in Sequential Recommendation [[arXiv 2026.12.07](https://arxiv.org/abs/2612.12107)] [[GitHub](https://github.com/KevinC2015/RecScale)]

- 🌟LoopViM: Looped Visual Memory Transformer [[arXiv 2026.12.07](https://arxiv.org/abs/2612.11715)] [[GitHub](https://github.com/Inception3D/LoopViM)]

- 🌟Structure-from-Motion by Looping a Feedforward Transformer [[arXiv 2026.12.07](https://arxiv.org/abs/2612.10865)] [[GitHub](https://github.com/facebookresearch/loopmap)] [[Hugging Face](https://huggingface.co/facebook/loopmap)]

- 🌟TinyLoop: Selective Block Looping Makes Parameter-Efficient DiTs [[arXiv 2026.12.07](https://arxiv.org/abs/2612.10823)] [[GitHub](https://github.com/GVCLab/TinyLoop)]

- LoopHR: Efficient High-Resolution Image Generation via Detail-Aware Loop Allocation [[arXiv 2026.12.05](https://arxiv.org/abs/2612.09152)]

- JELLO: Learning to Loop Diffusion Transformers for Reward Alignment [[arXiv 2026.12.05](https://arxiv.org/abs/2612.09015)]

- 🌟LoopDrive: Compact End-to-End Autonomous Driving with Selectively Looped Transformers [[arXiv 2026.12.03](https://arxiv.org/abs/2612.06316)] [[GitHub](https://github.com/AFARI-Research/LoopDrive)]

- BiLoopFormer: Reusing a Shared Transformer Stack Forward and Backward for Vision [[arXiv 2026.12.02](https://arxiv.org/abs/2612.03102)]

- Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers [[arXiv 2026.12.01](https://arxiv.org/abs/2612.02451)]

- LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control [[arXiv 2026.11.30](https://arxiv.org/abs/2611.41903)]

- 🌟IGGLoop: Instance-Grounded Gaussian Looped Transformer for Feed-Forward 4D Driving Scene Reconstruction [[arXiv 2026.11.30](https://arxiv.org/abs/2611.41178)] [[GitHub](https://github.com/Crist-123/IGGLoop)]

- 🌟Thinking Deeper, Not Longer: Adaptive Looped Latent Reasoning for Video [[arXiv 2026.11.30](https://arxiv.org/abs/2611.40542)] [[GitHub](https://github.com/jbistanbul/vloop)]

- 🌟Looped-WAM: Efficient Robotic Manipulation via Looped World Action Modeling [[arXiv 2026.11.26](https://arxiv.org/abs/2611.36219)] [[GitHub](https://github.com/Looped-WAM/Looped-WAM)]

- Loop4D: Embodied World Modeling with 4D VAEs and Looped Diffusion Transformers [[arXiv 2026.11.25](https://arxiv.org/abs/2611.34199)]

- Where to Approximate: Understanding and Accelerating Looped Multi-View Reconstruction [[arXiv 2026.11.25](https://arxiv.org/abs/2611.33948)]

- LoopFit: Retrofitting Pretrained Diffusion Transformers with Recurrent Refinement [[arXiv 2026.11.24](https://arxiv.org/abs/2611.32175)]

- 🌟LoopDVR: Looped Transformer for Efficient Dense Visual Recognition [[arXiv 2026.11.24](https://arxiv.org/abs/2611.32067)] [[GitHub](https://github.com/Intellindust-AI-Lab/LoopDVR)]

- 🌟Distill to Loop: Turning Pretrained Diffusion Transformers into Looped Models with Adjustable Depth [[arXiv 2026.11.24](https://arxiv.org/abs/2611.31977)] [[GitHub](https://github.com/WinterCCC/Distill-to-Loop)] [[Hugging Face](https://huggingface.co/ShimaRinC/Distill-to-Loop)]

- 🌟DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers [[arXiv 2026.11.23](https://arxiv.org/abs/2611.30844)] [[GitHub](https://github.com/OneBoxCream/DyLoMo-DiT)] [[Hugging Face](https://huggingface.co/OneCreamBox)]

- MoR4Rec: Mixture-of-Recursion for Sequential Recommendation [[arXiv 2026.11.22](https://arxiv.org/abs/2611.29462)]

- 🌟loopxDINO: Dense Visual Prediction via Iterative Latent Reasoning [[arXiv 2026.11.22](https://arxiv.org/abs/2611.29180)] [[GitHub](https://github.com/axjing/loopxDINO)]

- R2WM: Recursive Reasoning Wireless Model for Long-Horizon mmWave Beam Prediction [[arXiv 2026.11.21](https://arxiv.org/abs/2611.28774)]

- dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement [[arXiv 2026.11.19](https://arxiv.org/abs/2611.26275)]

- 🌟LoopedWAM: Looped World Action Models for Elastic Inference [[arXiv 2026.11.19](https://arxiv.org/abs/2611.25595)] [[GitHub](https://github.com/anhdao69/LoopedWAM)] [[Hugging Face](https://huggingface.co/anhdao69/LoopedWAM)]

- 🌟One Block Is Enough: LoopMR for Accelerated MRI Reconstruction [[arXiv 2026.11.11](https://arxiv.org/abs/2611.14947)] [[GitHub](https://github.com/hym97/LoopMR)]

- WiFo-R: Wireless Foundation Model with Recurrent Channel Representation [[arXiv 2026.11.08](https://arxiv.org/abs/2611.11275)]

- Beyond Quadratic Attention: Separable Gaussian Operators for ODE Vision Transformers [[arXiv 2026.11.05](https://arxiv.org/abs/2611.08236)]

- ElTab: Elastically Looped Tabular Transformers [[arXiv 2026.10.30](https://arxiv.org/abs/2610.41819)]

- Depth through Recurrence: Towards Ultra-Efficient On-Device ASR [[arXiv 2026.10.27](https://arxiv.org/abs/2610.37833)]

- 🌟Recursive CLIP: Vision-Language Distillation with Looped Transformer Blocks [[arXiv 2026.10.25](https://arxiv.org/abs/2610.34563)] [[GitHub](https://github.com/SamsungLabs/Recursive-CLIP-Vision-Language-Distillation-with-Looped-Transformer-Blocks)]

- LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth [[arXiv 2026.10.25](https://arxiv.org/abs/2610.34157)]

- Tiny Recursive Policy: Recursive Latent Refinement for Visuomotor Control [[arXiv 2026.10.23](https://arxiv.org/abs/2610.33288)]

- 🌟Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation [[arXiv 2026.10.21](https://arxiv.org/abs/2610.30128)] [[GitHub](https://github.com/Elpmis117/LoopRec)]

- 🌟Looped Uniform Diffusion Language Models [[arXiv 2026.10.21](https://arxiv.org/abs/2610.30066)] [[GitHub](https://github.com/SaitejaUtpala/looped_udlm)] [[Hugging Face](https://huggingface.co/saitejautpala/looped_udlm)]

- 🌟recAMPLIFY: Large-Scale Pretraining of Recursive Protein Language Models [[arXiv 2026.10.19](https://arxiv.org/abs/2610.26747)] [[GitHub](https://github.com/chandar-lab/AMPLIFY/tree/recamplify)] [[Hugging Face](https://huggingface.co/chandar-lab/recamplify)]

- Chain Dimension Scaling: Communication-Efficient Loop-Style Scaling for Industrial Short-Video Ranking [[arXiv 2026.10.12](https://arxiv.org/abs/2610.16415)]

- Recurrent In-Context Learning for Tabular Foundation Models [[arXiv 2026.10.10](https://arxiv.org/abs/2610.14998)]

- Scaling RNA Foundation Models through Iterative Refinement [[arXiv 2026.10.09](https://arxiv.org/abs/2610.13106)]

- One Block, Multiple Depths: Recurrent Vision Transformers with Depth-Programmed Experts [[arXiv 2026.10.08](https://arxiv.org/abs/2610.12448)]

- LiFT: Loop Flow Transformers [[arXiv 2026.10.04](https://arxiv.org/abs/2610.05538)]

- LoopMoEVR: Loop-Based Degradation-Aware Mixture-of-Experts for Unified UHD Video Restoration [[arXiv 2026.10.04](https://arxiv.org/abs/2610.05109)]

- 🌟ALoDLM: Adaptively Looped Diffusion Language Models [[arXiv 2026.10.03](https://arxiv.org/abs/2610.04198)] [[GitHub](https://github.com/amazon-science/ALoDLM)] [[Hugging Face](https://huggingface.co/amazon/ALoDLM-8B)]

- LAST: Looped Audio Spectrogram Transformer [[arXiv 2026.10.01](https://arxiv.org/abs/2610.01926)]

- 🌟Looped Diffusion Transformer [[arXiv 2026.09.30](https://arxiv.org/abs/2609.40305)] [[GitHub](https://github.com/OpenSenseNova/Looped-DiT)]

- LoopVL: Recurrent Visual Intelligence [[arXiv 2026.09.29](https://arxiv.org/abs/2609.38426)]

- Thinking in Depth, Speaking Directly: Recurrent Latent Reasoning for Paralinguistically Grounded Spoken Dialogue [[arXiv 2026.09.29](https://arxiv.org/abs/2609.37818)]

- 🌟Looped Actor: Depth-Recurrent Reasoning Models for Reinforcement Learning [[arXiv 2026.09.29](https://arxiv.org/abs/2609.37432)] [[GitHub](https://github.com/camail-official/LoopedActor)]

- 🌟LoopICL: Looping a single transformer block to solve tabular tasks [[arXiv 2026.09.28](https://arxiv.org/abs/2609.36108)] [[GitHub](https://github.com/amirbalef/loopicl)]

- FlexLoop: Depth-Elastic Looped Policies for Adaptive Test-Time Computation in Deep RL [[arXiv 2026.09.28](https://arxiv.org/abs/2609.34488)]

- LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking [[arXiv 2026.09.27](https://arxiv.org/abs/2609.33306)]

- Depth through recurrence: Looped transformers for flow-matching TTS [[arXiv 2026.09.24](https://arxiv.org/abs/2609.29768)]

- CoReLoop: Parameter-Efficient Controlled Recurrent Refinement for Audio Deepfake Detection [[arXiv 2026.09.17](https://arxiv.org/abs/2609.19818)]

- LoopVAE: Recurrent Depth Across Scales for Visual Tokenization [[arXiv 2026.09.10](https://arxiv.org/abs/2609.11516)]

- Training-Free Hidden-State Refinement for Flow-Matching Image Generators, *AAAI 2027* [[arXiv 2026.08.29](https://arxiv.org/abs/2608.29160)]

- Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision [[arXiv 2026.08.05](https://arxiv.org/abs/2608.04879)]

- Soft Mixture-of-Recursions: Going Deeper with Recursive Vision Transformers [[arXiv 2026.07.01](https://arxiv.org/abs/2607.00774)]

- Looped World Models [[arXiv 2026.06.16](https://arxiv.org/abs/2606.18208)]

- Recursive Scaling in Masked Diffusion Models [[arXiv 2026.06.16](https://arxiv.org/abs/2606.18022)]

- Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition [[arXiv 2026.06.08](https://arxiv.org/abs/2606.09357)]

- 🌟Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion [[CVPR 2026 2026.06.05](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Edge-RecViT_Efficient_Vision_Transformer_via_Semantic-Refined_Dynamic_Recursion_CVPR_2026_paper.html)] [[GitHub](https://github.com/RicardoLee510520/Edge-RecViT)]

- 🌟Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers [[arXiv 2026.06.03](https://arxiv.org/abs/2606.04678)] [[GitHub](https://github.com/idiap/LARM)]

- 🌟Fixed-Point Masked Generative Modeling [[arXiv 2026.05.29](https://arxiv.org/abs/2605.31215)] [[GitHub](https://github.com/andreamiele/fp-mgm)]

- 🌟Déjà View: Looping Transformers for Multi-View 3D Reconstruction [[arXiv 2026.05.28](https://arxiv.org/abs/2605.30215)] [[GitHub](https://github.com/nv-tlabs/dvlt)]

- Recursive Vision Transformer with Dynamic Depth and Width Adjustment for Resource-Efficient Image Semantic Communication [[arXiv 2026.05.27](https://arxiv.org/abs/2606.00114)]

- Looped Diffusion Language Models [[arXiv 2026.05.25](https://arxiv.org/abs/2605.26106)]

- Investigating Single-Block Recurrence in Vision Transformers for Image Recognition [[arXiv 2026.05.11](https://arxiv.org/abs/2605.10661)]

- LoopVLA: Learning Sufficiency in Recurrent Refinement for Vision-Language-Action Models [[arXiv 2026.05.11](https://arxiv.org/abs/2605.09948)]

- RD-ViT: Recurrent-Depth Vision Transformer for Semantic Segmentation with Reduced Data Dependence Extending the Recurrent-Depth Transformer Architecture to Dense Prediction [[arXiv 2026.05.05](https://arxiv.org/abs/2605.03999)]

- Visual Implicit Autoregressive Modeling, *ICML 2026* [[arXiv 2026.05.02](https://arxiv.org/abs/2605.01220)]

- ELT: Elastic Looped Transformers for Visual Generation, *EDGE 2026* [[arXiv 2026.04.10](https://arxiv.org/abs/2604.09168)]

- Vision Tiny Recursion Model (ViTRM): Parameter-Efficient Image Classification via Recursive State Refinement [[arXiv 2026.03.19](https://arxiv.org/abs/2603.19503)]

- 🌟Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning [[arXiv 2026.02.08](https://arxiv.org/abs/2602.07845)] [[GitHub](https://github.com/rd-vla/rd-vla)]

- 🌟LoopViT: Scaling Visual ARC with Looped Transformers [[arXiv 2026.02.02](https://arxiv.org/abs/2602.02156)] [[GitHub](https://github.com/WenjieShu/LoopViT)]

- Fixed Point Diffusion Models [[arXiv 2024.01.16](https://arxiv.org/abs/2401.08741)]

- ResidualTransformer: Residual Low-Rank Learning with Weight-Sharing for Transformer Layers, *ICASSP 2024* [[arXiv 2023.10.03](https://arxiv.org/abs/2310.02489)]

- Beyond Universal Transformer: block reusing with adaptor in Transformer for automatic speech recognition [[arXiv 2023.03.23](https://arxiv.org/abs/2303.13072)]

- Parameter-Efficient Conformers via Sharing Sparsely-Gated Experts for End-to-End Speech Recognition, *Interspeech 2022* [[arXiv 2022.09.17](https://arxiv.org/abs/2209.08326)]

- 🌟ACORT: A Compact Object Relation Transformer for Parameter Efficient Image Captioning, *Neurocomputing 2022* [[arXiv 2022.02.11](https://arxiv.org/abs/2202.05451)] [[GitHub](https://github.com/jiahuei/sparse-image-captioning)]

- Parameter Efficient Multimodal Transformers for Video Representation Learning, *ICLR 2021* [[arXiv 2020.12.08](https://arxiv.org/abs/2012.04124)]
<!-- END:papers -->

## Blogs and other resources

- [Loop-Model FLOPs and Memory in an Ablation Chain](https://huskydoge.github.io/husky-blog/posts/recursive_models/loop-cost/) · a worked cost model for looped language models.
- [Awesome-Loop-Models](https://github.com/huskydoge/Awesome-Loop-Models) · catalog of all loop-model research.
- [A Survey of Looped Transformers](https://github.com/Hoyant-Su/Looped-Transformers) · 250-page survey reviewing 670 works with 166 open-source repos and 77 Hugging Face checkpoints ([Preprint](https://doi.org/10.6084/m9.figshare.35397742)).

## Contributing

Add a paper by appending an entry to [data/papers.json](data/papers.json) and running `python3 scripts/build.py`. Do not edit the generated list in this README by hand; the same command redraws the trend charts in `assets/`. See [CONTRIBUTING.md](CONTRIBUTING.md) for the entry format and the inclusion rule.

## License

[MIT](LICENSE)
