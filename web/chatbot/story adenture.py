"""
SDK => Software Development Kit
Functional requirements:
- users should be able enter a prompt as input
- the prompt is passed to gemini
- the response is then passed back to the user
"""
# aplication progamming inferface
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


def generate_prompt(description):
    instruction = f"""
    Generate a short story based on the description given below and for each moment of climax, 
    give me four options for the direction of the story and I will choose what happense next. 
    Repeat afterwards.

    Story description: {description}
    """

    return instruction

responeses = []

while True:
    print("Welome to Gemini Storytelling adventure!")
    description = input("What should your story be about? (Write 'stop' to end): ").lower()

    if description == "stop":
        break

    prompt = generate_prompt(description)

    response = generate_content(prompt)

    print("")
    print("Response: ", end="")

    response_text = []

    for chunk in response:
        response_text.append(chunk.text)
        print(clean_up_text(chunk.text), end="", flush=True)
    responeses.append(" ".join(response_text))