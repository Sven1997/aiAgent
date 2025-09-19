import argparse
import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types



def main():
    load_dotenv()

    parser = argparse.ArgumentParser()
    parser.add_argument("user_prompt")
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args()

    if not args.user_prompt:
        print("Please add a prompt to the call, i.e. uv run main.py <prompt>")
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    user_prompt = args.user_prompt

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    response = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages)

    if args.verbose:
        print("User prompt:", user_prompt)
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)
    print("Response:")
    print(response.text)

if __name__ == "__main__":
    main()
