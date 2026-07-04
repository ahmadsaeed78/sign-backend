# from openai import OpenAI

# client = OpenAI()

# SYSTEM_PROMPT = """
# You are converting sentences into sign language keywords.

# Rules:

# Remove helper words.

# Keep only meaningful sign words.

# Examples

# I want to drink water
# ↓

# ["i","drink","water"]

# میں پانی پینا چاہتا ہوں

# ↓

# ["میں","پانی","پینا"]

# Return JSON array only.
# """

# def extract_keywords(text):

#     response = client.chat.completions.create(
#         model="gpt-4.1-mini",
#         messages=[
#             {
#                 "role":"system",
#                 "content":SYSTEM_PROMPT
#             },
#             {
#                 "role":"user",
#                 "content":text
#             }
#         ]
#     )

#     return eval(response.choices[0].message.content)


import os
from dotenv import load_dotenv

from openai import OpenAI


load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize the client for OpenRouter
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENAI_API_KEY,  # Replace with your actual OpenRouter key
)

SYSTEM_PROMPT = """
You are a sign language keyword extractor.

Rules:
- Accept English, Urdu, or Roman Urdu.
- Return ONLY a JSON array.
- Always convert keywords to English.
- Remove helper words.

Examples:sk-o

Input:
I want to drink water

Output:
["i", "drink", "water"]

Input:
میں پانی پینا چاہتا ہوں

Output:
["i", "drink", "water"]

Input:
mein pani peena chahta hoon

Output:
["i", "drink", "water"]

Input:
مجھے کھانا کھانا ہے

Output:
["i", "eat", "food"]
"""

def extract_keywords(text):
    response = client.chat.completions.create(
        # Choose a model available on OpenRouter
        model="openai/gpt-oss-20b:free", 
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )

    # Note: eval() works if the model returns a perfect string representation of a list,
    # but using json.loads() is generally safer for parsing JSON outputs.
    import json
    content = response.choices[0].message.content
    if content is None:
        return []
    return json.loads(content)