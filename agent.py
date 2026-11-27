from datetime import datetime
import os

from pydantic_ai import Agent
from pydantic_ai.models.ollama import OllamaModel
from pydantic_ai.providers.ollama import OllamaProvider

model = OllamaModel(
    "qwen3:0.6b",
    provider=OllamaProvider(base_url="http://localhost:11434/v1"),
)


# Tools are Python functions that the agent can call.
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


agent = Agent(
    model=model,
    tools=[get_current_datetime, calculate_sum, save_note, read_notes],
    system_prompt=(
        "You are a helpful assistant with access to tools. "
        "You MUST call the appropriate tool whenever the user asks for the current "
        "date or time, math sums, or saving/reading notes. "
        "Never guess or make up the date, time, calculations, or notes."
    ),
)


def main():
    print("Welcome to the Pydantic AI Agent!")
    print(
        "You can ask me to get the current date and time, calculate the sum of "
        "two numbers, save a note, or read saved notes."
    )
    print("Type 'exit' to quit the program.")
    history = []
    while True:
        user_input = input("\nYou: ").strip()
        if not user_input:
            continue
        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        response = agent.run_sync(user_input, message_history=history)
        history = response.all_messages()
        print(f"\nAgent: {response.output}\n")


if __name__ == "__main__":
    main()