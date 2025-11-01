from dotenv import load_dotenv
from openai import OpenAI
import os
import sys


def main():
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Missing OPENAI_API_KEY in environment or .env", file=sys.stderr)
        sys.exit(1)

    client = OpenAI(api_key=api_key)
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": "Say 'pong'."}],
            max_tokens=10,
            temperature=0,
        )
        print(response.choices[0].message.content.strip())
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()


