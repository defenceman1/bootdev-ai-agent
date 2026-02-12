import os
from re import VERBOSE
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMENI_API_KEY")
if api_key is None:
    raise RuntimeError("No API-key found")
client = genai.Client(api_key=api_key)


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="user prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    input = parser.parse_args()

    message = [types.Content(role="user", parts=[types.Part(text=input.user_prompt)])]

    prompt = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=message,
    )

    if prompt.usage_metadata is None:
        raise RuntimeError("usage metadata is None")

    if input.verbose:
        print(
            f"User prompt: {input}\n"
            f"Prompt tokens: {prompt.usage_metadata.prompt_token_count}\n",
            f"Response tokens: {prompt.usage_metadata.candidates_token_count}\n",
            f"Response:\n{prompt.text}",
        )
    else:
        print(prompt.text)


"""
User prompt: Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.
Prompt tokens: 20
Response tokens: 101
Response:
Boot.dev excels by offering a highly interactive and gamified learning experience that goes beyond passive video tutorials. It provides hands-on coding challenges directly in your browser with immediate feedback and a structured curriculum, ensuring learners build foundational skills in key backend languages like Go and Python, alongside crucial concepts such as databases, APIs, system design, and testing. This practical, project-based approach, coupled with clear progression paths, makes it exceptionally effective for mastering the real-world skills required for a backend development career.
"""

if __name__ == "__main__":
    main()
