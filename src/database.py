import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# Define persistent storage path for ChromaDB
DB_DIR = os.path.join(os.getcwd(), "vector_db")
RULES_FILE = os.path.join(os.getcwd(), "data", "rules", "python3_rules.txt")

def initialize_vector_db():
    print("🔄 Initializing Vector Database Pipeline...")
    
    # 1. Document Loading
    if not os.path.exists(RULES_FILE):
        raise FileNotFoundError(f"Missing rules file at {RULES_FILE}. Please create it first.")
    
    loader = TextLoader(RULES_FILE)
    documents = loader.load()
    print("📝 Step 1: Raw documentation loaded successfully.")

    # 2. Text Chunking (Crucial for Token Optimization)
    # Splitting text by double newlines to keep individual rules completely intact
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50,
        separators=["\n\n", "\n", " "]
    )
    chunks = text_splitter.split_documents(documents)
    print(f"✂️ Step 2: Document split into {len(chunks)} optimized chunks.")

    # 3. Generating Vector Embeddings
    # We use a free, local HuggingFace embedding model so we don't rely on cloud billing for vectors
    print("🧠 Step 3: Initializing local HuggingFace Embedding model (all-MiniLM-L6-v2)...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # 4. Storage into local ChromaDB
    print("💾 Step 4: Storing mathematical text vectors into local ChromaDB storage...")
    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=DB_DIR
    )
    
    print("✅ Vector Database successfully built and saved locally inside /vector_db folder!")
    return vector_db

if __name__ == "__main__":
    initialize_vector_db()