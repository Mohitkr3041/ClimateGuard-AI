from src.rag import get_context

def run_research_agent(location: str, risk_type: str) -> str:
    """
    The Research Agent pulls factual, localized context from the vector database.
    """
    print(f"Research Agent: Gathering context for {risk_type} in {location}...")
    context = get_context(location, risk_type)
    return context
