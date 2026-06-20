import os
# Disable ChromaDB telemetry to prevent warnings
os.environ["ANONYMIZED_TELEMETRY"] = "False"
from src.ui import launch_ui
from dotenv import load_dotenv

if __name__ == "__main__":
    # Ensure environment variables are loaded
    load_dotenv()
    
    print("Starting ClimateGuard AI...")
    
    # Check if Watsonx credentials are provided
    if not os.getenv("WATSONX_APIKEY") or os.getenv("WATSONX_APIKEY") == "your-ibm-cloud-api-key":
        print("\nWARNING: Watsonx API key is not configured.")
        print("The UI will launch, but the LLM agents will return fallback messages.")
        print("To fully run the agents, please set WATSONX_APIKEY, WATSONX_URL, and WATSONX_PROJECT_ID in a .env file.\n")

    launch_ui()
