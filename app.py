import time

import streamlit as st

from main import agent_loop

st.set_page_config(
    page_title="Joke AI Agent Pro",
    page_icon=":joy:",
    layout="centered",
)

st.title("Joke AI Agent Pro")
st.write("Ask for a joke. If the model is unavailable, the app falls back to local jokes.")

if "chat" not in st.session_state:
    st.session_state.chat = []

for role, message in st.session_state.chat:
    st.chat_message(role).write(message)

user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.chat.append(("user", user_input))
    st.chat_message("user").write(user_input)

    with st.spinner("Finding a joke for you..."):
        time.sleep(0.5)
        response = agent_loop(user_input)

    placeholder = st.empty()
    typed_text = ""
    for char in response:
        typed_text += char
        placeholder.markdown(f"**{typed_text}**")
        time.sleep(0.02)

    st.session_state.chat.append(("assistant", response))
