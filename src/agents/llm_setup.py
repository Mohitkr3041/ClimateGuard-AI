import os
from langchain_ibm import WatsonxLLM
from src.config import WATSONX_URL, WATSONX_APIKEY, WATSONX_PROJECT_ID, GRANITE_MODEL_ID

def get_llm():
    """
    Initializes and returns the IBM Watsonx LLM instance using the Granite model.
    """
    # For testing without real API keys, we can use a mock or fallback, but here
    # we assume the user will provide valid keys when running.
    
    try:
        llm = WatsonxLLM(
            model_id=GRANITE_MODEL_ID,
            url=WATSONX_URL,
            apikey=WATSONX_APIKEY,
            project_id=WATSONX_PROJECT_ID,
            params={
                "decoding_method": "greedy",
                "max_new_tokens": 1000,
                "min_new_tokens": 1,
                "temperature": 0.0,
                "repetition_penalty": 1.0
            }
        )
        return llm
    except Exception as e:
        print(f"Failed to initialize Watsonx LLM: {e}")
        # Return None or a mock if we want to run UI without keys for demo purposes
        return None
