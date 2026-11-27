from datetime import datetime
import os

from pydantic_ai import Agent
from pydantic_ai.models.ollama import OllamaModel
from pydantic_ai.providers.ollama import OllamaProvider
import streamlit as st

st.set_page_config(page_title="Pydantic AI Agent", page_icon="🤖")
st.title("Pydantic AI Agent")
st.caption("Ask for the current date/time, add two numbers, or save/read notes.")


@st.cache_resource
def get_agent() -> Agent:
    model = OllamaModel(
        "qwen3:0.6b",
        provider=OllamaProvider(base_url="http://localhost:11434/v1"),
    )

    def get_current_datetime() -> str:
        """Returns the current date and time as a string."""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def calculate_sum(a: int, b: int) -> int:
        """Calculates the sum of two integers."""
        return a + b

    def save_note(note: str) -> str:
        """Saves a note to a text file so it can be recalled later."""
        with open("notes.txt", "a") as f:
            f.write(note + "\n")
        return "Note saved successfully."

    def read_notes() -> str:
        """Reads all saved notes from the text file."""
        if not os.path.exists("notes.txt"):
            return "No notes found."
        with open("notes.txt", "r") as f:
            notes = f.readlines()
        return "".join(notes) if notes else "No notes found."

    return Agent(
        model=model,
        tools=[get_current_datetime, calculate_sum, save_note, read_notes],
        system_prompt=(
            "You are a helpful assistant that can perform various tasks such as "
            "providing the current date and time, calculating sums, and managing notes. "
            "Use the provided tools to assist the user with their requests."
        ),
    )


agent = get_agent()

# Store UI display messages and Pydantic AI message history across Streamlit reruns
if "ui_messages" not in st.session_state:
    st.session_state.ui_messages = []
if "ai_history" not in st.session_state:
    st.session_state.ai_history = []

# Render existing chat messages
for msg in st.session_state.ui_messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Handle new user input
if prompt := st.chat_input("Type a message..."):
    st.session_state.ui_messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = agent.run_sync(prompt, message_history=st.session_state.ai_history)
            st.session_state.ai_history = result.all_messages()
            reply = result.output
            st.markdown(reply)

    st.session_state.ui_messages.append({"role": "assistant", "content": reply})