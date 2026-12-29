import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def generate_ai_response(system_prompt, user_prompt):
    """Call an OpenAI-compatible chat completions endpoint from the server."""
    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("AI is not configured. Add OPENAI_API_KEY in Vercel Project Settings > Environment Variables.")

    endpoint = os.environ.get("OPENAI_API_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.7,
    }
    request = Request(
        endpoint + "/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": "Bearer " + api_key, "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=45) as response:
            result = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:400]
        raise RuntimeError("The AI provider returned an error. Check your API key, model and usage limits. " + detail) from exc
    except (URLError, TimeoutError) as exc:
        raise RuntimeError("Could not reach the AI provider. Check the server connection and try again.") from exc

    try:
        answer = result["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise RuntimeError("The AI provider returned an unexpected response.") from exc
    if not isinstance(answer, str) or not answer.strip():
        raise RuntimeError("The AI provider returned an empty response.")
    return answer.strip()
