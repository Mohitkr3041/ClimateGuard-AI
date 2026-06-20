# ClimateGuard AI: Climate Risk Advisor for Local Communities 🌍

**ClimateGuard AI** is an AI-powered sustainability application aligned with SDG 13 (Climate Action). It leverages a multi-agent AI architecture and Retrieval-Augmented Generation (RAG) to help users—such as students, local communities, NGOs, and community leaders—understand local climate risks and receive tailored sustainability recommendations, preparedness checklists, and long-term adaptation plans.

## 🌟 Core Features

- **Retrieval-Augmented Generation (RAG)**: Ingests specific climate documents and stores them in ChromaDB using Sentence Transformers, allowing agents to fetch factual, context-aware information.
- **Agentic AI Workflow**:
  - **Research/Retrieval Agent**: Pulls relevant context from the RAG pipeline.
  - **Risk Assessment Agent**: Analyzes the context to generate an impact analysis.
  - **Sustainability Advisor Agent**: Provides short-term actionable recommendations.
  - **Action Planning Agent**: Develops long-term adaptation plans and checklists.
  - **Coordinator Agent**: Orchestrates the agents and compiles a comprehensive, structured report.
- **Interactive UI**: A beautiful, easy-to-use Gradio interface.
- **Powered by IBM Granite**: Uses IBM watsonx.ai to run state-of-the-art Granite models.

---

## 🏗️ Architecture

```mermaid
graph TD
    User([User]) --> UI[Gradio UI]
    UI --> Coordinator[Coordinator Agent]
    
    subgraph Agentic Workflow
        Coordinator --> Research[Research/Retrieval Agent]
        Coordinator --> Risk[Risk Assessment Agent]
        Coordinator --> Sustainability[Sustainability Advisor Agent]
        Coordinator --> Planning[Action Planning Agent]
    end
    
    subgraph RAG Pipeline
        Research --> VectorDB[(ChromaDB)]
        Ingestion[Document Ingestion Script] --> SentenceTransformers[Sentence Transformers Embeddings]
        SentenceTransformers --> VectorDB
        RawDocs[Climate Documents] --> Ingestion
    end
    
    Research -- Retrieved Context --> Coordinator
    Risk -- Risk Analysis --> Coordinator
    Sustainability -- Recommendations --> Coordinator
    Planning -- Adaptation Plan --> Coordinator
    Coordinator -- Final Formatted Response --> UI
```

---

## 🛠️ Tech Stack
- **Python 3.10+**
- **LangChain & langchain-ibm** (Agentic workflow & Watsonx API integration)
- **IBM Granite Models** (Core LLM engine)
- **ChromaDB** (Vector database)
- **Sentence Transformers** (Embeddings)
- **Gradio** (User Interface)

---

## 🚀 Setup Instructions

### 1. Clone the repository
Navigate to the project directory:
```bash
cd ClimateGuard-AI
```

### 2. Create a Virtual Environment & Install Dependencies
It's recommended to use a virtual environment:
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the root directory (`ClimateGuard-AI/.env`) and add your IBM Watsonx credentials:
```env
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_APIKEY=your-ibm-cloud-api-key
WATSONX_PROJECT_ID=your-watsonx-project-id
GRANITE_MODEL_ID=ibm/granite-13b-chat-v2
```

### 4. Ingest Documents (Initialize RAG Pipeline)
Before running the UI, you need to process the climate documents into the vector database. We have provided sample documents in `data/sample_documents/`.
```bash
python src/ingestion.py
```
*Note: This will create a `vector_db` folder containing the ChromaDB.*

### 5. Run the Application
Launch the Gradio interface:
```bash
python main.py
```
Open the local URL provided in the terminal (usually `http://127.0.0.1:7860/`) to use ClimateGuard AI!

---

## 🤝 Responsible AI Considerations
- **Explainability & Transparency**: The RAG pipeline clearly states the context sources used to generate the report. The multi-agent workflow allows developers to see exactly what each agent outputted.
- **Privacy**: The application processes data locally (vector DB) and only sends specific prompts to the Watsonx API. No user PII is required or stored.
- **Fairness**: By using community-level climate action guidelines as the RAG source, the application aims to provide unbiased, scientific recommendations to all locations.
