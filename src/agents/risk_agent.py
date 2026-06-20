from langchain_core.prompts import PromptTemplate
from src.agents.llm_setup import get_llm

def run_risk_agent(location: str, risk_type: str, context: str) -> str:
    """
    The Risk Assessment Agent analyzes the retrieved context to generate a Risk Assessment.
    """
    print(f"Risk Agent: Assessing {risk_type} risks for {location}...")
    
    llm = get_llm()
    if not llm:
        return "Risk Assessment: (LLM not configured. Please set Watsonx API keys.)"

    prompt_template = PromptTemplate.from_template(
        """You are an expert climate risk analyst. 
Based on the following retrieved context, provide a detailed risk assessment and impact analysis 
for {risk_type} in the location: {location}.

Context:
{context}

Risk Assessment and Impact Analysis:
"""
    )
    
    chain = prompt_template | llm
    response = chain.invoke({"risk_type": risk_type, "location": location, "context": context})
    
    # Handle response depending on whether it's an AIMessage object or string
    return response.content if hasattr(response, 'content') else str(response)
