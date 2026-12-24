# FasiyaChatbot
A lightweight multi-turn chatbot built with Google Gemini(gemini-2.5-flash) that remembers  conversation history across messages.
# Fasiya Chatbot (Gemini + Conversation Memory)

A simple, conversational AI chatbot powered by *Google Gemini* (⁠ gemini-2.5-flash ⁠). It maintains multi-turn context by storing both user prompts and model responses in a conversation history list so follow-up questions feel natural.

## Features
•⁠  ⁠*Multi-Turn Memory:* Appends each user message and AI reply to a ⁠ conversation ⁠ list so the model remembers earlier turns in the chat.
•⁠  ⁠*Gemini 2.5 Flash:* Uses ⁠ client.models.generate_content(model="gemini-2.5-flash", ...) ⁠ for fast, responsive replies.
•⁠  ⁠*Graceful Error Handling:* Wraps API calls in a ⁠ try/except ⁠ block to return a friendly error message instead of crashing.

## Tech Stack
•⁠  ⁠*Language:* Python 3
•⁠  ⁠*LLM:* Google Gemini (⁠ gemini-2.5-flash ⁠) via the Google GenAI SDK
•⁠  ⁠*Interface / Runner:* Streamlit (optional)

## Getting Started

1.⁠ ⁠*Clone the repository*
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/<your-repo>.git
   cd <your-repo>
