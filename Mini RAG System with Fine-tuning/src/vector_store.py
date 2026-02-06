import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

class VectorStore:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        """
        Initializes the VectorStore with a specific SentenceTransformer model.
        
        Args:
           model_name (str): The name of the model to load from HuggingFace.
                             'all-MiniLM-L6-v2' is a great default: fast and accurate.
        """
        print(f"Loading embedding model: {model_name}...")
        self.model = SentenceTransformer(model_name)
        self.index = None
        self.documents = []  # To store the actual text chunks corresponding to vectors

    def add_documents(self, documents):
        """
        Embeds a list of text chunks and adds them to the FAISS index.
        
        Args:
            documents (list of str): List of text chunks to index.
        """
        if not documents:
            return

        print("Generating embeddings...")
        embeddings = self.model.encode(documents)
        
        # FAISS works with float32 (single precision) numpy arrays
        embeddings = np.array(embeddings).astype('float32')
        
        # Dimension of the embeddings (e.g., 384 for MiniLM)
        dimension = embeddings.shape[1]
        
        # Initialize the index if it hasn't been created yet
        if self.index is None:
            self.index = faiss.IndexFlatL2(dimension)  # L2 = Euclidean Distance
            
        self.index.add(embeddings)
        
        # Keep track of the documents so we can return the text later, not just IDs
        self.documents.extend(documents)
        print(f"Added {len(documents)} documents to the store.")

    def search(self, query, k=3):
        """
        Searches for the k most similar documents to the query.
        
        Args:
            query (str): The user's question.
            k (int): Number of chunks to retrieve.
            
        Returns:
            list of str: The most relevant text chunks.
        """
        if self.index is None:
            return []

        # Embed the query
        query_vector = self.model.encode([query])
        query_vector = np.array(query_vector).astype('float32')
        
        # Search the index
        distances, indices = self.index.search(query_vector, k)
        
        # Retrieve the actual text for the found indices
        results = []
        for idx in indices[0]:
            if idx < len(self.documents):
                results.append(self.documents[idx])
                
        return results

if __name__ == "__main__":
    # Simple test
    vs = VectorStore()
    docs = ["Berlin is the capital of Germany.", "Paris is the capital of France.", "Madrid is the capital of Spain."]
    vs.add_documents(docs)
    
    query = "What is the capital of France?"
    results = vs.search(query, k=1)
    print(f"Query: {query}")
    print(f"Result: {results}")
