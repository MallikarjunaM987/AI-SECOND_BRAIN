import ollama
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OllamaEmbeddings

# Use the same model we used for embedding
embeddings = OllamaEmbeddings(model="llama3")

def ask_brain(question):
    print(f"🧠 Searching for: {question}")
    
    # 1. Load the persistent memory
    try:
        vector_db = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
    except Exception as e:
        return {"answer": f"❌ Error loading memory: {e}. Did you run ingest.py?", "sources": []}

    # 2. Find the top 4 most relevant matches from the PDF library
    results = vector_db.similarity_search(question, k=4)
    
    # Extract unique source filenames
    sources = list(set([res.metadata.get("source", "Unknown") for res in results]))
    
    # Combine the matches into one "Context" block
    context = "\n---\n".join([res.page_content for res in results])

    # 3. Create the prompt for the local Llama 3
    full_prompt = f"""
    You are a helpful AI librarian. Use the following PDF context to answer the user's question.
    If the answer is NOT in the context, use your general knowledge.
    
    CONTEXT:
    {context}
    
    QUESTION:
    {question}
    
    ANSWER:
    """
    
    # 4. Generate the response using Ollama
    try:
        response = ollama.generate(model="llama3", prompt=full_prompt)
        return {"answer": response['response'], "sources": sources}
    except Exception as e:
        return {"answer": f"❌ Error generating response: {e}", "sources": []}
