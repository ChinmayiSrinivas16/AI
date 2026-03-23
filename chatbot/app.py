import streamlit as st
import requests

st.set_page_config(page_title="Vehicle AI Assistant", layout="centered")

st.title("🚗 Vehicle Support AI Chatbot")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    else:
        st.chat_message("assistant").write(msg["content"])

# Input box
user_input = st.chat_input("Describe your vehicle issue...")

if user_input:
    # Save user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    try:
        with st.spinner("Thinking..."):

            response = requests.post(
                "http://localhost:5000/chat",
                json={"message": user_input}
            )

            if response.status_code == 200:
                bot_reply = response.json()["response"]
            else:
                bot_reply = "❌ " + response.json()["error"]

    except:
        bot_reply = "❌ Backend not running"

    # Save bot reply
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
    st.chat_message("assistant").write(bot_reply)