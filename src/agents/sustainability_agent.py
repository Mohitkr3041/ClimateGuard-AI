from langchain_core.prompts import PromptTemplate
from src.agents.llm_setup import get_llm

def run_sustainability_agent(location: str, risk_type: str, context: str) -> str:
    """
    The Sustainability Advisor Agent formulates short-term actionable sustainability recommendations.
    """
    print(f"Sustainability Agent: Generating recommendations for {risk_type} in {location}...")
    
    llm = get_llm()
    if not llm:
        return "Sustainability Recommendations: (LLM not configured. Please set Watsonx API keys.)"

    prompt_template = PromptTemplate.from_template(
        """You are a sustainability advisor. 
Based on the following retrieved context, provide actionable short-term sustainability recommendations 
for local communities facing {risk_type} in {location}.

Context:
{context}

Sustainability Recommendations:
"""
    )
    
    chain = prompt_template | llm
    response = chain.invoke({"risk_type": risk_type, "location": location, "context": context})
    
    return response.content if hasattr(response, 'content') else str(response)
