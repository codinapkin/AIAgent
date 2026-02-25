import os, argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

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

    ai_reply = client.models.generate_content(model="gemini-2.5-flash", contents=messages)

    if ai_reply == None:
        raise RuntimeError("did not receive reply from AI")
    
    #print(ai_reply)
    if args.verbose:
        print(f'User prompt: \n"{user_prompt}"\n')
        print(f"Prompt tokens: {ai_reply.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {ai_reply.usage_metadata.candidates_token_count}\n")
    print(f"Response: \n{ai_reply.text}")


if __name__ == "__main__":
    main()
