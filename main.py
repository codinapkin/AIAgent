import os, argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import SYSTEM_PROMPT
from functions import call_function

def main():
    #print("Hello from aiagent!")

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("Gemini API key not found")
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`
    
    client = genai.Client(api_key=api_key)

    user_prompt = args.user_prompt

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]

    for _ in range(20):
        ai_reply = client.models.generate_content(model="gemini-2.5-flash", 
                                                contents=messages,
                                                config=types.GenerateContentConfig(tools=[call_function.available_functions],
                                                                                    system_instruction=SYSTEM_PROMPT,
                                                                                    )
                                                                                )

        if ai_reply == None:
            raise RuntimeError("did not receive reply from AI")
        
        if ai_reply.candidates != None:
            for c in ai_reply.candidates:
                messages.append(c.content)
        
        ai_function_calls = ai_reply.function_calls

        #print(ai_reply)
        if args.verbose:
            print(f'User prompt: \n"{user_prompt}"\n')
            print(f"Prompt tokens: {ai_reply.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {ai_reply.usage_metadata.candidates_token_count}\n")

        if ai_function_calls != None:
            function_responses = []
            for f in ai_function_calls:
                function_call_result = call_function.call_function(f, args.verbose)

                if len(function_call_result.parts) == 0:
                    raise Exception("Error: function call did not return content parts")
                if function_call_result.parts[0].function_response == None:
                    raise Exception("Error: function did not return FunctionResponse object")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception("Error: FunctionResponse object did not have content")
                
                function_responses.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            
            messages.append(types.Content(role="user", parts=function_responses))
            

        else:
            print(f"Response: \n{ai_reply.text}")
            break


if __name__ == "__main__":
    main()
