# 🇧🇳 Brunei AI Vision — Full Conversation

> **Date:** August 23, 2026
> **Participants:** Wafi Supri (user) + pi (coding assistant)
> **Context:** Building a national AI for Brunei Darussalam using SLM + RAG

---

## Part 1: How does one build an LLM?

**Wafi:** How does one build an LLM?

**Assistant:** Here's the full pipeline:

1. **Data Collection & Processing** — Crawl the web, filter, tokenize (BPE/SentencePiece). Dataset: 1–15 trillion tokens.
2. **Architecture Design** — Decoder-only Transformer, causal masking, SwiGLU FFN, RoPE, RMSNorm, residual connections. Example: 7B model ≈ 32 layers, 4096 dim, 32 heads.
3. **Pre-training** — Autoregressive next-token prediction. Thousands of GPUs (A100/H100/B200) for 1–3 months. Cost for a 7B model: $50K–$200K in compute. Requires 3D parallelism + ZeRO (Megatron-LM, DeepSpeed).
4. **Post-training** — SFT on instruction data, then RLHF/DPO for alignment.
5. **Evaluation** — MMLU, HumanEval, GSM8K, MT-Bench.
6. **Serving** — Quantization (GPTQ, AWQ, GGUF), vLLM/TensorRT-LLM for inference.

**Realistic paths:**

| Approach | Cost | Skill Level | Time |
|----------|------|-------------|------|
| Train from scratch | $50K–$10M+ | Expert | 3–12 months |
| Continue pre-training | $5K–$100K | Advanced | 1–4 weeks |
| Fine-tune (LoRA) | $0–$500 | Beginner | Hours–days |
| Hosted service | Pay-per-token | None | Instant |

---

## Part 2: Is there an SLM?

**Wafi:** Is there an SLM?

**Assistant:** Yes — **Small Language Model** (100M–3B parameters).

| | LLM | SLM |
|---|---|---|
| Parameters | 7B–500B+ | 100M–3B |
| Hardware | Multiple GPUs, 100GB+ VRAM | Single GPU, edge devices, even CPU |
| Inference cost | High | Low |
| Speed | Slow | Fast |
| Capability | Broad | Narrower, task-specific |

**Popular SLMs:** Microsoft Phi-3/Phi-4 (1.5B–14B), Google Gemma 2 (2B–9B), Qwen 2.5 (0.5B–3B), Llama 3.2 (1B–3B), SmolLM (135M–1.7B), Apple OpenELM (270M–1.1B).

**Why SLMs are trending:** On-device inference, RAG pipelines, low fine-tuning cost, privacy, low latency.

**Tradeoff:** Weaker at general knowledge, but for specific tasks + RAG, a well-tuned SLM often matches an LLM at a fraction of the cost.

---

## Part 3: SLM vs LLM for Brunei — The Strategy

**Wafi:** Should I go for SLM or LLM if I want to build a national one, for my country Brunei. I have this idea of using RAG, that's pretty much it. With the amount of compute power needed to build one, that shutdown my dream of building one. Maybe I could tinker here and there.

**Assistant:** Your dream is absolutely achievable — you just need the right strategy.

**The brutal truth:** Training a 7B+ model from scratch = 2,000+ GPUs × 3 months = $5M–$10M. Not realistic for an individual.

**The winning formula:** SLM + RAG + Fine-tuning.

Why this works for Brunei:
- **Brunei Malay / Bahasa Melayu** → Fine-tune multilingual SLM on Bruneian corpus
- **Brunei-specific knowledge** (customs, laws, history, Jawi, MIB) → RAG on curated docs
- **Low compute budget** → Runs on 1 consumer GPU (RTX 4090 ≈ $2K)
- **Data sovereignty** → All on-premise, no cloud dependency
- **Scalable** → Start small, grow

**Recommended stack:**

| Component | Choice |
|-----------|--------|
| Base model | Qwen 2.5 1.5B or Phi-3.5-mini 3.8B |
| Fine-tuning | LoRA/QLoRA on RTX 4090 (~$50 compute) |
| Embeddings | BGE-M3 or Multilingual-e5-small |
| Vector DB | Qdrant, Chroma, or PostgreSQL + pgvector |
| Framework | LangChain or LlamaIndex |

**3-Phase Plan:**

**Phase 0: Tinker ($0)** — Download Qwen 2.5 0.5B, collect Brunei public data, try minimal RAG.
**Phase 1: MVP ($2K–$5K)** — Buy RTX 4090, fine-tune Qwen 2.5 1.5B with QLoRA, deploy RAG.
**Phase 2: National ($10K–$50K)** — Scale to Phi-3.5 3.8B, partner with government/universities, deploy on-premise.

**Things to do TODAY:**
1. Collect Brunei data (Pelita Brunei, laws, tourism, YouTube transcripts, Wikipedia)
2. Test Qwen 2.5 0.5B on your laptop: `pipe("Apa kabar? Siapa nama kamu?")`
3. Build minimal RAG with 10 PDFs + Chroma

**The key insight:** *"A 1.5B model fine-tuned on Brunei data + RAG on Brunei documents + running on a single GPU will outperform GPT-4 on Brunei-specific questions. Guaranteed."*

---

*Conversation archived by pi on August 23, 2026. Full transcript saved with Wafi Supri's consent for the tutorial01 repository.*