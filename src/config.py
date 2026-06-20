import os
from dotenv import load_dotenv

# Load environment variables from a .env file if present
load_dotenv()

# IBM Watsonx Configuration
# Please set these variables in your environment or in a .env file
WATSONX_URL = os.getenv("WATSONX_URL", "https://us-south.ml.cloud.ibm.com")
WATSONX_APIKEY = os.getenv("WATSONX_APIKEY", "your-ibm-cloud-api-key")
WATSONX_PROJECT_ID = os.getenv("WATSONX_PROJECT_ID", "your-watsonx-project-id")

# We use IBM Granite as the core LLM for our Agentic workflow.
# We default to a Llama 3 Instruct model because the available IBM Granite base models in this region
# do not support the text_generation endpoint required for LangChain agents.
GRANITE_MODEL_ID = os.getenv("GRANITE_MODEL_ID", "meta-llama/llama-3-3-70b-instruct")

# Vector Database Configuration
CHROMA_PERSIST_DIRECTORY = os.getenv("CHROMA_PERSIST_DIRECTORY", "./vector_db")

# Path to the raw documents for RAG ingestion
DATA_DIRECTORY = os.getenv("DATA_DIRECTORY", "./data/sample_documents")
