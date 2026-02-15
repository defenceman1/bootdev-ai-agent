import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from function_definitions import available_functions
from functions.call_function import call_function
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
    cmd_input = parser.parse_args()

    message = [
        types.Content(role="user", parts=[types.Part(text=cmd_input.user_prompt)])
    ]

    loop_stop = 0

    while loop_stop <= 10:
        loop_stop += 1
        prompt = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=message,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            ),
        )
        if prompt.function_calls:
            message.append(prompt.candidates[0].content)
            for f in prompt.function_calls:
                function_call_response = call_function(f, cmd_input.verbose)
                if not function_call_response or not function_call_response.parts:
                    raise Exception("Function call returned no response")
                if cmd_input.verbose:
                    print(
                        f"-> {function_call_response.parts[0].function_response.response['result']}"
                    )
                else:
                    print(function_call_response)
                message.append(function_call_response)
        else:
            break

    if prompt.usage_metadata is None:
        raise RuntimeError("usage metadata is None")

    if cmd_input.verbose:
        print(
            f"User prompt: {cmd_input}\n"
            f"Prompt tokens: {prompt.usage_metadata.prompt_token_count}\n",
            f"Response tokens: {prompt.usage_metadata.candidates_token_count}\n",
            f"Response:{prompt.text}",
        )
    else:
        print(prompt.text)


if __name__ == "__main__":
    main()
