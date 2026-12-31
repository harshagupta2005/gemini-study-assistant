# gemini-study-assistant
Gemini-powered technical mentor using system prompt engineering and Python function calling for dynamic tool integration.
# Gemini Context & Tool-Calling Assistant

A lightweight LLM assistant built with the **Google Gen AI SDK (`gemini-2.5-flash`)** demonstrating **structured system prompting**, **context engineering**, and **Python function calling (tool integration)**.

## Features
- **System Instruction Engineering:** Enforces deterministic, mentor-style technical responses.
- **Tool Integration:** Dynamically invokes Python functions (`get_topic_checklist`) to ground LLM outputs in structured study checklists.

## Setup
pip install google-genai
export GEMINI_API_KEY="your_api_key"
python app.py
