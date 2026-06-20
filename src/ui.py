import gradio as gr
from src.agents.coordinator import run_coordinator

def generate_report(location: str, risk_type: str):
    """
    Entry function for the Gradio UI.
    """
    if not location or not risk_type:
        return "Please enter both a Location and select a Risk Type."
    
    # Run the coordinator agent which manages the sub-agents and RAG
    report = run_coordinator(location, risk_type)
    return report

def launch_ui():
    """
    Builds and launches the Gradio interface.
    """
    # Pre-defined risk types according to the requirements
    risk_options = [
        "Heatwave", 
        "Flood", 
        "Air Pollution", 
        "Water Scarcity"
    ]
    
    with gr.Blocks(title="ClimateGuard AI") as demo:
        gr.Markdown(
            """
            # 🌍 ClimateGuard AI: Climate Risk Advisor for Local Communities
            *An SDG 13 (Climate Action) aligned AI application to help users understand climate risks and receive sustainability recommendations.*
            """
        )
        
        with gr.Row():
            with gr.Column(scale=1):
                location_input = gr.Textbox(
                    label="Location", 
                    placeholder="e.g., Mumbai, Miami, Local Village", 
                    info="Enter the city, region, or specific community location."
                )
                risk_input = gr.Dropdown(
                    choices=risk_options, 
                    label="Climate Risk Type", 
                    info="Select the primary climate risk to assess."
                )
                submit_btn = gr.Button("Generate Assessment & Plan", variant="primary")
            
            with gr.Column(scale=2):
                output_display = gr.Markdown(
                    label="AI Report", 
                    value="*Your comprehensive climate risk report will appear here...*"
                )
        
        submit_btn.click(
            fn=generate_report,
            inputs=[location_input, risk_input],
            outputs=output_display
        )
        
        gr.Markdown(
            """
            ---
            ### ℹ️ About This Project
            This application uses a multi-agent AI architecture (Risk Assessment, Research/Retrieval, Sustainability Advisor, Action Planning) powered by IBM Granite via Watsonx. It utilizes Retrieval-Augmented Generation (RAG) using ChromaDB to ground responses in specific climate documents.
            """
        )

    # Launch the interface
    demo.launch(share=False, server_name="127.0.0.1", theme=gr.themes.Soft())
