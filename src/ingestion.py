import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from src.config import DATA_DIRECTORY, CHROMA_PERSIST_DIRECTORY

def ingest_documents():
    print(f"Loading documents from {DATA_DIRECTORY}...")
    
    # Load all text files in the data directory
    # If you have PDFs, you can add PyPDFLoader here as well
    loader = DirectoryLoader(DATA_DIRECTORY, glob="**/*.txt", loader_cls=TextLoader)
    documents = loader.load()
    
    if not documents:
        print("No documents found. Please ensure there are text files in the data directory.")
        return

    print(f"Loaded {len(documents)} document(s).")
    
    # Split text into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        length_function=len,
        is_separator_regex=False,
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Split documents into {len(chunks)} chunks.")

    # Initialize Sentence Transformers Embeddings
    print("Initializing embedding model (Sentence Transformers)...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # Store in ChromaDB
    print(f"Storing embeddings in ChromaDB at {CHROMA_PERSIST_DIRECTORY}...")
    # Clean up existing DB if needed (optional)
    if os.path.exists(CHROMA_PERSIST_DIRECTORY):
        print("Vector database already exists. Appending to it.")
    
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_PERSIST_DIRECTORY
    )
    # Chroma persists automatically in newer versions when persist_directory is passed, 
    # but we can explicitly call persist if using an older version.
    vectorstore.persist()
    print("Ingestion complete. Vector database is ready.")

if __name__ == "__main__":
    # Ensure directory exists
    os.makedirs(DATA_DIRECTORY, exist_ok=True)
    ingest_documents()
