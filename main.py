
import os
import json

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, ValidationError

# 1. Load environment variables
load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError("OPENROUTER_API_KEY not found in .env file")

# 2. OpenRouter client
client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

MODEL = "openrouter/free"

# 3. Define Pydantic model
class AIResponse(BaseModel):
    answer: str
    topic: str
    key_points: list[str]

# 4. Chat memory
chat_history = []

MAX_MESSAGES = 10

# 5. System instructions
SYSTEM_PROMPT = """
You are a helpful AI assistant.

Answer the user's questions clearly and simply.

Remember the previous conversation.

Return:
- answer: Your complete answer.
- topic: The main topic of the conversation.
- key_points: Important points in a list.

Follow the provided JSON schema.
"""

# 6. Function to ask AI
def ask_ai(user_input):

    global chat_history

# Create conversation messages
    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

# Add previous conversation
    messages.extend(chat_history)

# Add current question
    messages.append({
        "role": "user",
        "content": user_input
    })

    try:

# Send request to OpenRouter
        response = client.chat.completions.create(

            model=MODEL,

            messages=messages,

            response_format={
                "type": "json_schema",
                "json_schema": {
                    "name": "ai_response",
                    "strict": True,
                    "schema": AIResponse.model_json_schema()
                }
            },

            extra_body={
                "provider": {
                    "require_parameters": True
                }
            },

            temperature=0.7,
            max_tokens=1000
        )

# Get AI response
        message = response.choices[0].message

        if message.refusal:
            print("AI refused:", message.refusal)
            return None

        if not message.content:
            raise ValueError("AI returned an empty response")

# Convert JSON string into Python dictionary
        result = json.loads(message.content)

# Validate using Pydantic
        validated_result = AIResponse.model_validate(result)

# Save conversation to memory
        chat_history.append({
            "role": "user",
            "content": user_input
        })

        chat_history.append({
            "role": "assistant",
            "content": validated_result.model_dump_json()
        })

# Keep only recent messages
        chat_history = chat_history[-MAX_MESSAGES:]

        return validated_result

    except json.JSONDecodeError:
        print("Error: AI returned invalid JSON")
        return None

    except ValidationError as e:
        print("Pydantic validation error:")
        print(e)
        return None

    except Exception as e:
        print("API Error:", e)
        return None



# 7. Main application


def main():

    print("\n OPENROUTER STRUCTURED OUTPUT CHAT ")

    print("Type 'exit' to quit")
    print("Type 'reset' to clear chat memory")

    while True:

        user_input = input("\nYou: ").strip()

        if not user_input:
            print("Please enter a question.")
            continue

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        if user_input.lower() == "reset":
            chat_history.clear()
            print("Chat memory cleared!")
            continue

        result = ask_ai(user_input)

        if result:

            print("\n AI RESPONSE ")

            # Display structured output
            print(result.model_dump_json(indent=4))

            print("\nAnswer:", result.answer)
            print("Topic:", result.topic)
            print("Key Points:", result.key_points)


# 8. Run application


if __name__ == "__main__":
    main()
    