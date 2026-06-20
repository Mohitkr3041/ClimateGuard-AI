from langchain_core.prompts import PromptTemplate
from src.agents.llm_setup import get_llm

def run_planning_agent(location: str, risk_type: str, context: str) -> str:
    """
    The Action Planning Agent develops a Long-Term Climate Adaptation Plan and Preparedness Checklist.
    """
    print(f"Planning Agent: Creating adaptation plan for {risk_type} in {location}...")
    
    llm = get_llm()
    if not llm:
        return "Adaptation Plan & Checklist: (LLM not configured. Please set Watsonx API keys.)"

    prompt_template = PromptTemplate.from_template(
        """You are a long-term climate adaptation planner. 
Based on the following retrieved context, develop a Long-Term Climate Adaptation Plan 
and a Preparedness Checklist for {risk_type} in {location}.

Context:
{context}

Provide the response in two clearly labeled sections:
1. Long-Term Climate Adaptation Plan
2. Preparedness Checklist
"""
    )
    
    chain = prompt_template | llm
    response = chain.invoke({"risk_type": risk_type, "location": location, "context": context})
    
    return response.content if hasattr(response, 'content') else str(response)
