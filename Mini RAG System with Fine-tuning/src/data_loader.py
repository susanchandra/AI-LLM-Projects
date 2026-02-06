import os

def load_text(filepath):
    """
    Reads the content of a text file.
    
    Args:
        filepath (str): Path to the text file.
        
    Returns:
        str: The full text content.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"The file {filepath} was not found.")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def chunk_text(text, chunk_size=500, overlap=50):
    """
    Splits text into chunks of a specified size with overlap.
    
    Args:
        text (str): The input text to split.
        chunk_size (int): The character limit for each chunk.
        overlap (int): The number of characters to overlap between chunks.
        
    Returns:
        list of str: A list of text chunks.
    """
    # Simple character-based chunking. 
    # In a production system, we'd use a token-based splitter (e.g., from LangChain)
    # but this keeps it dependency-light and understandable.
    
    chunks = []
    start = 0
    text_len = len(text)
    
    while start < text_len:
        end = start + chunk_size
        chunks.append(text[start:end])
        # Move forward by chunk_size minus overlap to create the sliding window effect
        start += (chunk_size - overlap)
        
    return chunks

if __name__ == "__main__":
    # Quick test to see if it works
    sample_text = "This is a test sentence to demonstrate how the chunking logic basically works."
    print(chunk_text(sample_text, chunk_size=20, overlap=5))
