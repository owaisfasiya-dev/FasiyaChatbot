conversation = []  # this list is chatbot's memory

def chat(user_message):
    # 1. add what user said to memory
    conversation.append({"role": "user", "parts": [{"text": user_message}]})
    # 2. send the entire conversation so far
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=conversation,
        )
        reply = response.text
    except Exception as e:
        return f"Sorry, something went wrong: {e}"

    # 3. add the AI's reply to memory too, so it remembers next time
    conversation.append({"role": "model", "parts": [{"text": reply}]})
    return reply