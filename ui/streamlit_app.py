import streamlit as st
import requests

st.title("🤖 AI Chatbot")

# 🔹 Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# 🔹 Display previous messages
for msg in st.session_state.messages:
    st.write(f"{msg['role']}: {msg['content']}")

# 🔹 User input
user_input = st.text_input("Ask something:")

if st.button("Send") and user_input:
    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Send full history to backend
    response = requests.post(
        "http://127.0.0.1:8000/chat",
        json=st.session_state.messages
    )

    data = response.json()

    # Debug (keep this)
    st.write(data)

    # Safe access
    reply = data.get("response", "Error: No response from API")

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })