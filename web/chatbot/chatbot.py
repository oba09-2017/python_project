"""
SDK => Software Development Kit
Functional requirements:
- users should be able enter a prompt as input
- the prompt is passed to gemini
- the response is then passed back to the user
"""

from google import genai
import os
from dotenv import load_dotenv

#  Gemini setup
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


def clean_up_text(text):
    return text.replace("###", "").replace("**", "")


def generate_content(prompt):

    response = client.models.generate_content_stream(
        model="gemini-3.5-flash", contents=prompt
    )

    return response


while True:
    prompt = input("Enter a prompt: ").lower()

    if prompt == "stop":
        break

    response = generate_content(prompt)

    print("")
    print("Response: ", end="")

    for chunk in response:
        print(clean_up_text(chunk.text), end="", flush=True)