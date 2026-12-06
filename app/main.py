import gradio as gr
import requests
from fastapi import FastAPI
LOCAL_OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
SYSTEM_PROMPT = "You are a coding assistant. Write the code in a code block and explain it in a few lines."


def generate_text(prompt: str, model_name: str):
    if not prompt: return "Please enter a prompt."
    try:
        data = { "model": model_name,
                "prompt": prompt, 
                "system": SYSTEM_PROMPT,
                "stream": False, 
                "think": False,
                "options": {
                            "num_ctx":4096,
                            "num_predict":2048,
                            "temperature":0.1,
                            }} #This constructs the JSON payload
        response = requests.post(LOCAL_OLLAMA_ENDPOINT, json=data)
        # response.raise_for_status()
        result = response.json()
        return result.get("response", result.get("error", "No response found."))
    except Exception as e:
        return f"An error occurred: {str(e)}"


# coding model pulled from the Ollama library
model_dropdown = gr.Dropdown(
    choices=["qwen2.5-coder:1.5b"],
    value="qwen2.5-coder:1.5b",
    label="Select Coding Model"
)
gui = gr.Interface(
    fn=generate_text,
    inputs=[gr.Textbox(lines=3, label="Your Prompt", placeholder="Ask for some code..."), model_dropdown],
    outputs=gr.Textbox(label="Generated Code"),
    title="Local Coding Assistant",
    description="Select a coding model to generate code. The model runs locally with Ollama."
)
app = FastAPI(title="Local Coding Assistant API")
app = gr.mount_gradio_app(app, gui, path="/")




# uvicorn app.main:app --port 8000