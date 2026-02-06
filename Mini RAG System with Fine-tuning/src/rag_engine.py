from transformers import pipeline

class RAGEngine:
    def __init__(self, vector_store):
        """
        Initializes the RAG Engine.
        
        Args:
            vector_store: An instance of the VectorStore class.
        """
        self.vector_store = vector_store
        print("Loading LLM (google/flan-t5-small)... this might take a moment.")
        # We use flan-t5-small for this demo because it runs fast on CPU.
        # For better quality, you could swap this for 'flan-t5-base' or 'flan-t5-large'.
        self.llm = pipeline("text2text-generation", model="google/flan-t5-small")

    def retrieve(self, query, k=3):
        """
        Retrieves relevant chunks from the vector store.
        """
        return self.vector_store.search(query, k=k)

    def optimize_context(self, retrieved_chunks):
        """
        Optimizes the retrieved context for the LLM.
        
        Strategy:
        1. Deduplicates chunks (if overlaps created duplicates).
        2. Concatenates them into a single string.
        """
        # Simple set to remove exact duplicates
        unique_chunks = list(set(retrieved_chunks))
        
        # Join them with newlines
        context_str = "\n\n".join(unique_chunks)
        return context_str

    def generate_answer(self, query):
        """
        Retrieves context and generates an answer using the LLM.
        """
        # 1. Retrieve
        print(f"Retrieving context for: '{query}'...")
        chunks = self.retrieve(query)
        
        # 2. Optimize Context
        context = self.optimize_context(chunks)
        
        # 3. Construct Prompt
        # FLAN-T5 works well with a simple instructional prompt.
        prompt = f"Question: {query}\n\nContext:\n{context}\n\nAnswer:"
        
        # 4. Generate
        # max_length controls the length of the generated output
        result = self.llm(prompt, max_length=128, do_sample=False)
        
        return {
            "answer": result[0]['generated_text'],
            "context": context  # Return context too, for explainability
        }
