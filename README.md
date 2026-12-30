# Structured Output Practice

A beginner-friendly Python project that demonstrates how to generate structured JSON responses from an AI model using **OpenRouter, OpenAI SDK, and Pydantic**.

The project also includes simple chat memory, allowing the AI to use previous conversation messages when answering new questions.

## Features

- Connect to AI models through OpenRouter.
- Generate structured JSON responses.
- Define response structure using Pydantic.
- Validate AI responses automatically.
- Maintain conversation history using chat memory.
- Reset chat memory using the `reset` command.
- Exit the application using the `exit` command.
- Securely store the API key using a `.env` file.

## Technologies Used

- Python
- OpenRouter API
- OpenAI Python SDK
- Pydantic
- python-dotenv

## Project Structure

```text
structured_output-practise/
│
├── .venv/
├── .env
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd structured_output-practise
```

### 2. Create a virtual environment

```bash
py -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your API key

Create a `.env` file in the project directory.

```env
OPENROUTER_API_KEY=openrouter_api_key
```

Get your API key from [OpenRouter](https://openrouter.ai/).

### 6. Run the application

```bash
python main.py
```

## How It Works

### 1. Structured Output

The AI generates responses in a predefined JSON format instead of unrestricted text.

Example response:

```json
{
    "answer": "Python is a programming language.",
    "topic": "Python",
    "key_points": [
        "Easy to learn",
        "High-level language",
        "Used in AI and web development"
    ]
}
```

### 2. Pydantic Validation

Pydantic checks whether the AI response follows the expected structure.

```python
class AIResponse(BaseModel):
    answer: str
    topic: str
    key_points: list[str]
```

### 3. Chat Memory

The application stores previous user and AI messages in a Python list.

This allows the AI to consider earlier messages when generating new responses.

**Note:** Chat memory is temporary. It is cleared when the application restarts.

## Available Commands

| Command | Description |
|---|---|
| `exit` | Exit the application |
| `reset` | Clear conversation memory |

## Learning Objectives

Through this project, I practised:

- Understanding structured output in LLM applications.
- Working with JSON and JSON Schema.
- Creating Pydantic models.
- Validating AI-generated responses.
- Connecting Python applications to OpenRouter.
- Managing API keys using environment variables.
- Implementing basic chat memory.
- Handling API and validation errors.

## Future Improvements

- Store chat history in a JSON file or database.
- Build a FastAPI backend.
- Connect the application with Postman.
- Add user-specific conversation memory.
- Implement streaming responses.

