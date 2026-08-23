# 🇧🇳 Brunei AI Vision — SLM + RAG for a Nation

> *"You don't need to match OpenAI. You just need to be good enough for Brunei."*

This folder captures a conversation about building a **national AI for Brunei Darussalam** — not by training a massive LLM from scratch, but by intelligently combining a **Small Language Model (SLM)** with **Retrieval-Augmented Generation (RAG)** and **lightweight fine-tuning**.

The conversation that follows was between **Wafi Supri** (dreamer, builder, Bruneian) and an AI coding assistant who helped turn an ambitious idea into a grounded, actionable plan.

---

## 📖 The Conversation (Full Transcript)

### 🤔 Q1: How does one build an LLM?

We started with the big question. The answer was honest about the scale:

| Stage | What's Involved | Cost |
|-------|----------------|------|
| Data Collection | Crawling, filtering, tokenization (1–15T tokens) | $$$ |
| Architecture Design | Decoder-only Transformer, RoPE, SwiGLU, RMSNorm | Design work |
| Pre-training | Thousands of GPUs for 1–3 months | **$50K–$10M+** |
| Post-training | SFT, RLHF/DPO, evaluation | $$$ |
| Serving | Quantization, vLLM, TensorRT-LLM | Ongoing |

**Verdict:** Training an LLM from scratch was a non-starter for an individual.

### 💡 Q2: Is there an SLM?

Yes — **Small Language Models** (100M–3B parameters). The lightbulb moment:

| LLM (7B–500B) | SLM (100M–3B) |
|---------------|---------------|
| Multiple GPUs, 100GB+ VRAM | **Single GPU, edge devices, even CPU** |
| High cost per token | **Low cost, can run locally** |
| Broad but slow | **Fast, task-specific** |
| $50K+ to train | **$10–$500 to fine-tune** |

Popular SLMs: **Phi-3/Phi-4**, **Qwen 2.5**, **Gemma 2**, **Llama 3.2** (1B–3B variants).

### 🎯 Q3: Should I go SLM or LLM for Brunei?

This is where it got real. The conclusion:

> **SLM + RAG + Fine-tuning = Brunei's national AI**

**Why this works for Brunei:**

| Need | Solution |
|------|----------|
| **Brunei Malay / Bahasa Melayu** | Fine-tune a multilingual SLM on Bruneian corpus |
| **Brunei-specific knowledge** (customs, laws, history, Jawi, MIB) | RAG on curated Brunei documents |
| **Low compute budget** | SLM runs on **1 consumer GPU** (RTX 4090 ≈ $2,000) |
| **Data sovereignty / privacy** | All data stays on-premise |
| **Scalable** | Start on a laptop, grow as needed |

---

## 🏗️ Recommended Architecture

```
┌─────────────────────────────────────────────────────┐
│                  User Query                          │
└─────────────────────┬───────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────┐
│  🔍 Retriever (BGE-M3 / Multilingual-e5-small)      │
│  ─── Searches Brunei document store                  │
└─────────────────────┬───────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────┐
│  📚 Knowledge Base (Vector DB: Qdrant / Chroma)      │
│  ─── Brunei laws, history, tourism, Jawi, MIB        │
└─────────────────────┬───────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────┐
│  🧠 SLM (Qwen 2.5 1.5B / Phi-3.5-mini 3.8B)        │
│  ─── Fine-tuned on Bruneian data + Retrieved context │
└─────────────────────┬───────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────┐
│            Bruneian AI Response                      │
└─────────────────────────────────────────────────────┘
```

**Recommended Stack:**
| Component | Choice | Why |
|-----------|--------|-----|
| Base Model | **Qwen 2.5 1.5B** or **Phi-3.5-mini 3.8B** | Strong Malay/Indonesian support |
| Fine-tuning | **QLoRA** on RTX 4090 | ~$50 compute, hours not days |
| Embeddings | **BGE-M3** or **Multilingual-e5-small** | Multilingual retrieval |
| Vector DB | **Chroma** or **Qdrant** | Lightweight, runs on a laptop |
| Orchestration | **LangChain** or **LlamaIndex** | Easy RAG pipelines |

---

## 🗺️ Phased Roadmap

### Phase 0: Tinker (You are here — $0)
```bash
pip install transformers accelerate
# Try Qwen 2.5 0.5B — runs on any laptop
```
- Collect Brunei public data (Pelita Brunei, laws, tourism, YouTube transcripts)
- Try a minimal RAG pipeline with 10 PDFs
- Experiment with prompting in Brunei Malay

### Phase 1: MVP (1–2 months — ~$2,000)
- Buy/rent an RTX 4090 or use RunPod/Vast.ai (~$0.50/hr)
- Fine-tune Qwen 2.5 1.5B with QLoRA on ~10K Brunei Q&A pairs
- Deploy RAG with Chroma on curated Brunei docs
- Build a simple chatbot UI (Gradio or Streamlit)

### Phase 2: National Pilot (6–12 months — ~$10K–$50K)
- Scale to Phi-3.5 3.8B or Llama 3.2 3B
- Partner with government agencies / universities for data access
- Deploy on-premise in Brunei (a few servers)
- Applications: Tourism assistant, legal FAQ, education tutor, government services

### Phase 3: Ecosystem
- Open-source the base model fine-tuned on Brunei data
- Build SDK for other Bruneian developers
- Expand to Jawi script support, local dialects

---

## 🚀 Quick Start (Do This Today)

### 1. Test a multilingual SLM on your laptop

```python
from transformers import pipeline

pipe = pipeline("text-generation", model="Qwen/Qwen2.5-0.5B")
print(pipe("Apa kabar? Ceritakan tentang Brunei.")[0]["generated_text"])
```

### 2. Build a minimal Brunei RAG

```python
# Install: pip install llama-index chromadb sentence-transformers
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

# Put some Brunei PDFs in ./brunei_data/
documents = SimpleDirectoryReader("brunei_data").load_data()
index = VectorStoreIndex.from_documents(documents)
query_engine = index.as_query_engine()

response = query_engine.query("Apakah ibu negara Brunei?")
print(response)
```

### 3. Data sources to collect

| Source | Type | Language |
|--------|------|----------|
| [Pelita Brunei](https://www.pelitabrunei.gov.bn) | News articles | Malay |
| [Laws of Brunei](https://www.agc.gov.bn) | Legal documents | English/Malay |
| Brunei Wikipedia entries | Encyclopedia | English/Malay |
| RTB (Radio Televisyen Brunei) | Broadcast transcripts | Malay |
| Tourism brochures | Promotional content | English/Malay |
| YouTube: Bruneian content creators | Video transcripts | Malay/English |

---

## 📂 Repository Structure

```
tutorial01/
├── README.md              ← Main repo README (20 languages playground)
├── main.*                 ← "Hello World" in 20 languages
├── hello-rust/            ← Rust project
├── index.html             ← Web UI for the languages
└── brunei-ai-vision/       ← 🇧🇳 You are here
    └── README.md          ← This file
```

---

## 💭 The Philosophy

> *"A 1.5B model fine-tuned on Brunei data + RAG on Brunei documents + running on a single GPU will outperform GPT-4 on Brunei-specific questions. Guaranteed."*

This isn't about competing with Silicon Valley. It's about **sovereignty** — having a national AI that:

1. **Understands Bruneian context** — Adat istiadat, MIB (Melayu Islam Beraja), Jawi, local expressions
2. **Respects Bruneian values** — You control the data, the training, and the deployment
3. **Serves Bruneian people** — Low cost, accessible, in our language
4. **Stays in Brunei** — No data leaves the country

---

## 🙏 Credits

This vision was shaped in a conversation between **Wafi Supri** and an AI coding assistant (pi) on **August 23, 2026**.

Built with ❤️ for Brunei Darussalam.

---

*"Bina AI Brunei — untuk kita, oleh kita."*