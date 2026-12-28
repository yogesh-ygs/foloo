
from google.genai.errors import APIError as GeminiAPIError
from openai import APIConnectionError, APIStatusError, RateLimitError

from app.ai.providers import ask_gemini, ask_openai


def test_provider(name, ask, prompt):
    print(f"\nTesting {name}...")
    try:
        print(ask(prompt))
    except GeminiAPIError as error:
        if "api key not valid" in error.message.lower():
            print("Gemini rejected GEMINI_API_KEY. Create a valid key and update backend/.env.")
        else:
            print(f"Gemini request failed (HTTP {error.code}, {error.status}).")
    except RateLimitError:
        print("OpenAI has no available quota or credits. Check account billing and usage limits.")
    except APIStatusError as error:
        print(f"OpenAI request failed (HTTP {error.status_code}). Check the key, model access, and account.")
    except APIConnectionError:
        print(f"Could not connect to {name}. Check network access and try again.")


def main():
    test_provider("Gemini", ask_gemini, "Reply with exactly: Gemini connected")
    test_provider("OpenAI", ask_openai, "Reply with exactly: OpenAI connected")


if __name__ == "__main__":
    main()
