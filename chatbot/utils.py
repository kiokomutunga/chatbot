from openai import OpenAI
from .models import Conversation

client = OpenAI(api_key="YOUR_API_KEY_HERE")

def get_chatbot_response(session_id, user_message):
    # Save user message
    Conversation.objects.create(session_id=session_id, role="user", content=user_message)

    # Load previous conversation (for memory)
    messages = [{"role": c.role, "content": c.content} for c in Conversation.objects.filter(session_id=session_id).order_by("timestamp")]

    # Call OpenAI
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages
    )

    bot_reply = response.choices[0].message.content.strip()

    # Save assistant message
    Conversation.objects.create(session_id=session_id, role="assistant", content=bot_reply)

    return bot_reply
