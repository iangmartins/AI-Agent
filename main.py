import os
import argparse
import sys
from prompts import system_prompt
from call_function import *
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

def main():
    if not api_key:
        raise RuntimeError("api key not found")
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    client = genai.Client(api_key=api_key)
    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions])
        )
        
        if not response.usage_metadata:
            raise RuntimeError("failed to access usage_metadata properties")
        
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        
        function_responses = []

        if response.function_calls:            
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, verbose=args.verbose)
                    
                if not function_call_result.parts:
                    raise Exception("Error: empty parts list")
                        
                if not function_call_result.parts[0].function_response:
                    raise Exception("Error: function not found")
                        
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("Error: response not found")
                    
                function_responses.append(function_call_result.parts[0])
                    
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
        else:
            print(response.text)
            break
        
        messages.append(types.Content(role="user", parts=function_responses))
    else:
        print("Error: maximum number of iterations reached")
        sys.exit(1)

main()