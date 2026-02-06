import os
import sys
from src.data_loader import load_text, chunk_text
from src.vector_store import VectorStore
from src.rag_engine import RAGEngine

def main():
    print("==================================================")
    print("       Mini RAG System (Retrieval Augmentation)   ")
    print("==================================================")
    
    # Paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(base_dir, 'data', 'knowledge_base.txt')
    
    # 1. Load Data
    print(f"\n[1] Loading Data from: {data_path}")
    try:
        raw_text = load_text(data_path)
        chunks = chunk_text(raw_text)
        print(f"    - Loaded {len(raw_text)} characters.")
        print(f"    - Split into {len(chunks)} chunks.")
    except Exception as e:
        print(f"Error loading data: {e}")
        return

    # 2. Build Vector Store
    print("\n[2] Initializing Vector Store...")
    vector_store = VectorStore()
    vector_store.add_documents(chunks)
    
    # 3. Initialize RAG Engine
    print("\n[3] Initializing RAG Engine...")
    rag_engine = RAGEngine(vector_store)
    
    # 4. Interaction Loop
    print("\n==================================================")
    print("System Goal: Ready! Ask questions about the knowledge base.")
    print("Type 'exit' to quit.")
    print("==================================================")
    
    while True:
        user_query = input("\nYour Question: ").strip()
        
        if user_query.lower() in ['exit', 'quit']:
            print("Goodbye!")
            break
            
        if not user_query:
            continue
            
        print("Thinking...")
        response = rag_engine.generate_answer(user_query)
        
        print("\n--- Answer ---")
        print(response['answer'])
        print("\n--- Context Used (Explainability) ---")
        print(response['context'])
        print("---------------------------------------")

if __name__ == "__main__":
    main()
