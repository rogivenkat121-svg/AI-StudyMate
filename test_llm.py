"""Quick check that your .env is set up and the LLM API responds.

Run:  python test_llm.py
"""
import os
import sys

from dotenv import load_dotenv

load_dotenv()

provider = os.getenv("LLM_PROVIDER", "").lower()
api_key = os.getenv("LLM_API_KEY")
model = os.getenv("LLM_MODEL")

if not (provider and api_key and model):
    sys.exit("Missing LLM_PROVIDER, LLM_API_KEY or LLM_MODEL. Check your .env file.")

prompt = "Reply with exactly: LLM connection OK"

try:
    if provider == "gemini":
        from google import genai
        client = genai.Client(api_key=api_key)
        reply = client.models.generate_content(model=model, contents=prompt).text
    elif provider == "openai":
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        r = client.chat.completions.create(
            model=model, messages=[{"role": "user", "content": prompt}]
        )
        reply = r.choices[0].message.content
    elif provider == "anthropic":
        import anthropic
        client = anthropic.Anthropic(api_key=api_key)
        r = client.messages.create(
            model=model, max_tokens=50, messages=[{"role": "user", "content": prompt}]
        )
        reply = r.content[0].text
    else:
        sys.exit(f"Unknown LLM_PROVIDER '{provider}'. Use gemini, openai or anthropic.")
except Exception as e:
    sys.exit(f"LLM call failed: {e}")

print("Response:", reply.strip())
