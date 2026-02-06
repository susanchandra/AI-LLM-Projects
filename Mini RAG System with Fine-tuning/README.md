# Mini RAG System

A simple, modular, and explainable **Retrieval-Augmented Generation (RAG)** system built in Python.

This project demonstrates how to build a RAG pipeline from scratch to answer questions based on a custom knowledge base (a simple text file). It uses **FAISS** for vector storage, **Sentence-Transformers** for embeddings, and **Google's FLAN-T5** for text generation.

##  Features

- **Custom Knowledge Base**: Loads data from `data/knowledge_base.txt`.
- **Vector Search**: Uses `FAISS` to find the most relevant text chunks.
- **Context-Aware Answers**: Generates answers using an LLM (`flan-t5-small`) based on retrieved facts.
- **Explainability**: Shows exactly which context chunks were used to generate the answer.
- **Modular Code**: Clean separation of Data Loading, Vector Storage, and RAG logic.

##  Project Structure

```
Mini RAG System/
├── data/
│   └── knowledge_base.txt    # Your source data (Q&A, articles, etc.)
├── src/
│   ├── data_loader.py        # logic to load and chunk text
│   ├── vector_store.py       # wrapper around FAISS & SentenceTransformer
│   └── rag_engine.py         # main logic: retrieve + generate
├── main.py                   # CLI entry point to run the app
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

##  Installation

1. **Install Dependencies**
   It's recommended to use a virtual environment.
   ```bash
   pip install -r requirements.txt
   ```

   *Note: Takes a few minutes to download the models (MiniLM and FLAN-T5) on the first run.*

## ▶ Usage

Run the main script:

```bash
python main.py
```

The system will:
1. Load and chunk the text from `data/knowledge_base.txt`.
2. Generate embeddings and index them in FAISS.
3. Start an interactive loop where you can ask questions.

### Example Interaction

**Question:**
> "What is the difference between fine-tuning and RAG?"

**Answer:**
> "Fine-tuning involves retraining the model's weights... RAG provides relevant context dynamically..."

**Context Used:**
> *(The system prints the exact text chunks it found to answer text).*

##  Concepts Explained

### What is RAG?
Retrieval-Augmented Generation (RAG) combines a **search engine** (Retriever) with a **text generator** (LLM). Instead of relying solely on what the AI "memorized" during training, it looks up relevant information in your private data and asks the AI to "read this and answer the question."

### Why RAG reduces Hallucinations?
"Hallucination" is when an AI confidently makes things up. RAG mitigates this by grounding the AI. The prompt effectively becomes:
> *"Here is some truth: [Retrieved Context]. Based ONLY on this, answer: [Question]"*

If the answer isn't in the context, a well-tuned RAG system will say "I don't know" rather than inventing a fact.

### How does the Vector Store work?
We convert text into **Embeddings** (lists of numbers). Sentences with similar meanings have embeddings that are mathematically close. We use **FAISS** to quickly calculate the distance between your Question's embedding and all the stored Document embeddings to find the best match.

### AUTHOR
B.Susan chandra
IIITDM KANCHEEPURAM (CSE-AI)
