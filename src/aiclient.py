import os
from openai import OpenAI

# Get API key from environment variable
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_ai(chat_history: str) -> str:
    """
    Send chat history to OpenAI and get a reply.
    """
    try:
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo", 
            messages=[
                {"role": "system", "content": "You are a witty, friendly, and helpful AI chatbot. Reply naturally like a human friend."},
                {"role": "user", "content": chat_history}
            ]
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"Error from AI: {str(e)}"
