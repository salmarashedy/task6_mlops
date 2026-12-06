# Lab 6 - Local AI Coding Assistant

A coding assistant that runs locally using Ollama, FastAPI and Gradio.

## Model
qwen2.5-coder:1.5b (from the Ollama library)

    ollama pull qwen2.5-coder:1.5b

## Run
    pip install -r requirements.txt
    uvicorn app.main:app --port 8000

## Screenshot
![screenshot](screenshot.png)