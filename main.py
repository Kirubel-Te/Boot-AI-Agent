import os
import sys
from dotenv import load_dotenv
import argparse
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`



def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("OPENROUTER_API_KEY is not set in the environment variables.")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    total_prompt_tokens = 0
    total_completion_tokens = 0
    for _ in range(20):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            temperature=0,
            tools=available_functions,
        )
        message = response.choices[0].message
        messages.append(message)

        if response.usage is None:
            raise RuntimeError(
                "Response usage is None. Something went wrong with the API call."
            )
        total_prompt_tokens += response.usage.prompt_tokens
        total_completion_tokens += response.usage.completion_tokens

        if not message.tool_calls:
            if not message.content:
                raise RuntimeError("Model returned an empty final response.")
            print(f"Response: {message.content}")
            break

        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, args.verbose)
            if not result_message.get("content"):
                raise RuntimeError(
                    f"Function {tool_call.function.name} returned empty content."
                )
            messages.append(result_message)
            if args.verbose:
                print(f"-> {result_message['content']}")
    else:
        print("Error: Agent did not produce a final response after 20 iterations.")
        sys.exit(1)

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {total_prompt_tokens}")
        print(f"Response tokens: {total_completion_tokens}")
if __name__ == "__main__":
    main()
