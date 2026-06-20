from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from src.config import CHROMA_PERSIST_DIRECTORY
import os

class RAGPipeline:
    def __init__(self):
        # Initialize the same embedding model used during ingestion
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        
        # Load the ChromaDB
        if not os.path.exists(CHROMA_PERSIST_DIRECTORY):
            print(f"Warning: Vector database not found at {CHROMA_PERSIST_DIRECTORY}. Please run ingestion.py first.")
            self.vectorstore = None
        else:
            self.vectorstore = Chroma(
                persist_directory=CHROMA_PERSIST_DIRECTORY,
                embedding_function=self.embeddings
            )
            self.retriever = self.vectorstore.as_retriever(search_kwargs={"k": 3})

    def retrieve_context(self, location: str, risk_type: str) -> str:
        """
        Retrieves relevant context from the vector database based on the location and risk type.
        """
        if not self.vectorstore:
            return "No local climate database available."

        query = f"Climate risk and sustainability for {risk_type} in {location}"
        
        try:
            docs = self.retriever.get_relevant_documents(query)
            context = "\n\n".join([doc.page_content for doc in docs])
            
            # Simple citation generation
            sources = set([doc.metadata.get("source", "Unknown") for doc in docs])
            citation = "\nSources: " + ", ".join(sources)
            
            return context + citation
        except Exception as e:
            print(f"Error during retrieval: {e}")
            return "Failed to retrieve context."

# Singleton instance for easy import
rag_pipeline = RAGPipeline()

def get_context(location: str, risk_type: str) -> str:
    return rag_pipeline.retrieve_context(location, risk_type)
