
import streamlit as st

from workflow import chatbot
from utils.helpers import save_chat, get_chat_history

st.set_page_config(
    page_title="AI Memory Chatbot",
    page_icon="🧠"
)

st.title("🧠 Stateful Conversational Agent")
st.write("Chat with an AI that remembers important information.")

user_id = st.text_input("Enter your User ID", value="user1")

if user_id:
    history = get_chat_history(user_id)

    for role, message in history:
        with st.chat_message(role):
            st.write(message)

    user_message = st.chat_input("Type your message...")

    if user_message:
        save_chat(user_id, "user", user_message)

        with st.chat_message("user"):
            st.write(user_message)

        result = chatbot.invoke(
    {
        "user_id": user_id,
        "message": user_message,
        "history": history,
        "response": ""
    },
    config={
        "configurable": {
           "thread_id": user_id + "_session2"
        }
    }
)

        response = result["response"]

        save_chat(user_id, "assistant", response)

        with st.chat_message("assistant"):
            st.write(response)

    with st.expander("View Memory Logs"):
        st.write(history)
