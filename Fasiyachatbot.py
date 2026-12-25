import streamlit as st
import os
from google import genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found!")
    st.stop()

# Initialize Gemini
client = genai.Client(api_key=api_key)

# Page title
st.title("Fasiya Chatbot")
st.write("Chat with Gemini AI!")

# Conversation memory
if "conversation" not in st.session_state:
    st.session_state.conversation = []

# Display previous messages
for message in st.session_state.conversation:
    role = "user" if message["role"] == "user" else "assistant"
    with st.chat_message(role):
        st.write(message["parts"][0]["text"])

# Chat input
user_message = st.chat_input("Ask me anything...")

if user_message:

    st.session_state.conversation.append({
        "role": "user",
        "parts": [{"text": user_message}]
    })

    with st.chat_message("user"):
        st.write(user_message)

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=st.session_state.conversation
        )

        reply = response.text

        st.session_state.conversation.append({
            "role": "model",
            "parts": [{"text": reply}]
        })

        with st.chat_message("assistant"):
            st.write(reply)

    except Exception as e:
        st.error(f"Something went wrong: {e}")
