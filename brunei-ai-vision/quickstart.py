#!/usr/bin/env python3
"""
🇧🇳 Brunei AI Quickstart — SLM + RAG

Run this to test a minimal Brunei RAG pipeline on your laptop.
No GPU required — works with CPU!

Usage:
    pip install transformers llama-index sentence-transformers chromadb
    python quickstart.py
"""

# Step 1: Test a multilingual SLM
print("=" * 60)
print("🇧🇳 Step 1: Testing a multilingual SLM (Qwen 2.5 0.5B)")
print("=" * 60)

try:
    from transformers import pipeline

    pipe = pipeline(
        "text-generation",
        model="Qwen/Qwen2.5-0.5B",
        max_new_tokens=50,
    )
    result = pipe("Apa kabar? Ceritakan tentang Brunei.")[0]["generated_text"]
    print(f"➡️  {result}\n")
except Exception as e:
    print(f"⚠️  Could not load model: {e}")
    print("   Try: pip install transformers torch\n")

# Step 2: Minimal RAG (if you have documents)
print("=" * 60)
print("🇧🇳 Step 2: Minimal RAG pipeline")
print("=" * 60)
print("""
To run RAG on your Brunei documents:

    from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

    documents = SimpleDirectoryReader("brunei_data").load_data()
    index = VectorStoreIndex.from_documents(documents)
    query_engine = index.as_query_engine()

    response = query_engine.query("Apakah ibu negara Brunei?")
    print(response)
""")

# Step 3: What's next
print("=" * 60)
print("🇧🇳 Step 3: Next steps")
print("=" * 60)
print("""
1. Collect Brunei data → put PDFs/TXT in ./brunei_data/
2. Run RAG pipeline → test with questions in Malay
3. Fine-tune Qwen 2.5 1.5B with QLoRA → needs an RTX 4090
4. Deploy as chatbot → use Gradio or Streamlit
""")