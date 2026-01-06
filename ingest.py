import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OllamaEmbeddings

# Find all PDF files in the 'data' folder
PDF_FILES = [f for f in os.listdir("data") if f.endswith(".pdf")]

if not PDF_FILES:
    print("❌ Error: Could not find any .pdf files in the 'data' folder.")
    exit()

print(f"📚 Found {len(PDF_FILES)} files: {', '.join(PDF_FILES)}")

def save_to_memory():
    all_chunks = []
    
    for filename in PDF_FILES:
        pdf_path = os.path.join("data", filename)
        print(f"📖 Reading {filename}...")
        
        try:
            loader = PyPDFLoader(pdf_path)
            data = loader.load()
            
            # Break it into small chunks
            text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
            chunks = text_splitter.split_documents(data)
            
            # Add metadata if it doesn't exist (loader usually does this, but let's be sure)
            for chunk in chunks:
                chunk.metadata["source"] = filename
                
            all_chunks.extend(chunks)
        except Exception as e:
            print(f"⚠️ Error reading {filename}: {e}")

    # 3. Create the Vector Database (Permanent Memory) using FAISS
    print(f"Converting {len(all_chunks)} chunks into math (Vectorizing)...")
    try:
        vector_db = FAISS.from_documents(
            documents=all_chunks,
            embedding=OllamaEmbeddings(model="llama3")
        )
        # Save the index locally
        vector_db.save_local("faiss_index")
        print("✅ SUCCESS! Your entire library is now stored in the AI's memory.")
    except Exception as e:
        print(f"❌ Error saving to memory: {e}")

if __name__ == "__main__":
    save_to_memory()
