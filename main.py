import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions
from prompts import system_prompt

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
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )

    if prompt.usage_metadata is None:
        raise RuntimeError("usage metadata is None")

    #    if prompt.function_calls:
    #       functions = zip(prompt.function_calls.name, prompt.function_calls.args)

    if input.verbose:
        print(
            f"User prompt: {input}\n"
            f"Prompt tokens: {prompt.usage_metadata.prompt_token_count}\n",
            f"Response tokens: {prompt.usage_metadata.candidates_token_count}\n",
            f"Response:\n{prompt.text}",
        )
        for f in prompt.function_calls:
            print(f"Calling function: {f.name}({f.args})")
    else:
        print(prompt.text)
        for f in prompt.function_calls:
            print(f"Calling function: {f.name}({f.args})")


if __name__ == "__main__":
    main()
