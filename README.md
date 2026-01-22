# CLI Persona Chat

A terminal-based AI chat agent that can adopt different personalities. Built with Python and the OpenAI API.

## Features
* **Multiple Personas:** Choose between a Python Tutor, an Angry Chef, or a Stoic Philosopher.
* **Context Awareness:** Maintains conversation history (memory) so the AI remembers previous turns.
* **Robust Error Handling:** Gracefully handles network errors and user interruptions.

## Setup

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/Jiaks95/cli-persona-chat.git](https://github.com/Jiaks95/cli-persona-chat.git)
    cd cli-persona-chat
    ```

2.  **Set up the environment**
    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # Mac/Linux
    source .venv/bin/activate
    ```

3.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure API Key**
    Create a `.env` file in the root directory:
    ```env
    OPENAI_API_KEY=sk-proj-your-key-here
    ```

5.  **Run**
    ```bash
    python main.py
    ```

## Technologies
* Python 3.12+
* OpenAI API (Responses Endpoint)
* `python-dotenv` for security