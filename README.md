# Pydantic AI Local Agent

A privacy-first, locally hosted AI assistant built with **Pydantic AI**, **Ollama**, and **Streamlit**. The agent autonomously calls typed Python tools, persists notes locally, and maintains multi-turn conversation memory—running 100% offline with zero cloud API costs.

## Features

- **Autonomous Tool Calling:** Dynamically selects and executes local Python functions based on user intent:
  - `get_current_datetime` – Retrieves the current local date and time.
  - `calculate_sum` – Computes exact integer addition without LLM arithmetic hallucination.
  - `save_note` – Appends persistent notes to a local `notes.txt` file.
  - `read_notes` – Recalls all previously saved notes.
- **Dual Interfaces:**
  - **Streamlit Web UI (`app.py`)** – Interactive browser chat interface with session-state memory.
  - **Terminal CLI (`agent.py`)** – Lightweight command-line loop for fast local testing.
- **100% Local Inference:** Powered by Ollama (`qwen3:1.7b`), keeping all prompts, tool outputs, and saved notes on your machine.

## Tech Stack

- **Agent Framework:** [Pydantic AI](https://ai.pydantic.dev/)
- **Local LLM Runtime:** [Ollama](https://ollama.com/) (`qwen3:1.7b`)
- **Frontend UI:** [Streamlit](https://streamlit.io/)
- **Package & Environment Manager:** [uv](https://docs.astral.sh/uv/)
- **Language:** Python 3.14+

## Project Structure

<img width="320" height="468" alt="image" src="https://github.com/user-attachments/assets/57ca7f49-4a8c-4434-b383-3df7e2c1b047" /> 


Agentic_AI/
├── app.py            # Streamlit web interface
├── agent.py          # Terminal CLI interface
├── pyproject.toml    # Project metadata and dependencies
├── .gitignore        # Ignores .venv, cache, and local notes.txt
└── README.md         # Project documentation



### Setup & Installation
1. Install uv.

2. Install and start Ollama and then pull the local model:
`ollama pull qwen3:0.6b`

### Clone & Install Dependencies
`git clone https://github.com/pushpaneupane710/Agentic_AI.git`
`cd Agentic_AI`
`uv sync`

### Usage
Run the Streamlit Web App (Recommended)
`uv run streamlit run app.py`

Run the Terminal CLI Agent
`uv run agent.py`

Example Prompts are: 
        "What is the current date and time?"

        "What is 148 + 392?"

        "Save a note: Follow up with the engineering team tomorrow."

        "Read all my saved notes."







