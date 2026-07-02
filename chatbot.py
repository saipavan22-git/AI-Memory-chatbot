"""
Handles communication with the Groq LLM.

Responsibilities:
1. Build the prompt using stored memories.
2. Send the prompt to the LLM.
3. Parse the JSON response.
4. Return the chatbot reply and extracted memories.
"""

import json
from groq import Groq

from config import GROQ_API_KEY, MODEL_NAME
from memory import memories_as_text

client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = """
You are an AI assistant with long-term memory.

Responsibilities:
1. Respond naturally to the user.
2. Extract durable user information for future conversations.
3. Update existing memories if the user provides new information.
4. Use stored memories to answer questions about the user.

Store only long-term facts such as:
- Name
- Company
- Profession
- Hometown
- Hobby
- Goals
- Preferences
- Skills
- Interests
- Favourite things

Ignore:
- Greetings
- Small talk
- Weather
- Temporary emotions
- Jokes
- One-time events

If the user changes information, replace the previous value.

Always return ONLY valid JSON.

Format:

{
  "response": "Natural response",
  "memories": {
      "key": "value"
  }
}

If there are no new memories:

{
  "response": "Natural response",
  "memories": {}
}
"""


def build_prompt(user_id, user_message):
    """
    Build the prompt using the user's stored memories
    and the latest message.
    """

    memories = memories_as_text(user_id)

    return f"""
Current User Memories:

{memories}

Current User Message:

{user_message}
"""


def parse_response(response_text):
    """
    Parse the JSON returned by the LLM.
    """

    try:
        result = json.loads(response_text)

    except json.JSONDecodeError:
        return (
            "Sorry, I couldn't understand that.",
            {}
        )

    reply = str(result.get("response", "")).strip()

    memories = result.get("memories", {})

    if not isinstance(memories, dict):
        memories = {}

    cleaned_memories = {}

    for key, value in memories.items():
        cleaned_memories[
            str(key).strip().lower()
        ] = str(value).strip()

    return reply, cleaned_memories


def chat(user_id, user_message):
    """
    Send the conversation to Groq and return:

    reply,
    extracted memories
    """

    try:

        completion = client.chat.completions.create(

            model=MODEL_NAME,

            temperature=0,

            response_format={
                "type": "json_object"
            },

            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": build_prompt(
                        user_id,
                        user_message
                    )
                }
            ]
        )

        response_text = completion.choices[0].message.content

        return parse_response(response_text)

    except Exception as error:

        return (
            f"Error: {error}",
            {}
        )