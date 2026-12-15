import json
import os
import urllib.request
from dataclasses import dataclass


@dataclass
class LLMResponse:
    text: str
    input_tokens: int
    cached_tokens: int
    output_tokens: int


def estimate_tokens(text: str) -> int:
    return max(1, len(text) // 4)


def call_provider(provider: str, system_prompt: str, messages: list[dict], model: str | None = None) -> LLMResponse:
    provider = provider.lower()
    if provider == "mock":
        return _call_mock(system_prompt, messages)
    if provider == "claude":
        return _call_claude(system_prompt, messages, model or "claude-sonnet-4-20250514")
    if provider == "gemini":
        return _call_gemini(system_prompt, messages, model or "gemini-2.5-flash")
    if provider == "openai":
        return _call_openai(system_prompt, messages, model or "gpt-4o-mini")
    raise ValueError(f"Unsupported provider: {provider}")


def _call_mock(system_prompt: str, messages: list[dict]) -> LLMResponse:
    full_in = system_prompt + "\n" + "\n".join(str(m.get("content", "")) for m in messages)
    in_tok = estimate_tokens(full_in)
    cached = estimate_tokens(system_prompt) if len(messages) > 1 else 0
    reply = (
        "## Structured Summary\n"
        "- Processed compact skill context without raw file bloat.\n"
        "- Ready for verification."
    )
    return LLMResponse(text=reply, input_tokens=in_tok, cached_tokens=cached, output_tokens=estimate_tokens(reply))


def _post_json(url: str, headers: dict, payload: dict) -> dict:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", **headers},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _call_claude(system_prompt: str, messages: list[dict], model: str) -> LLMResponse:
    api_key = os.environ["ANTHROPIC_API_KEY"]
    payload = {
        "model": model,
        "max_tokens": 1024,
        "system": [{"type": "text", "text": system_prompt, "cache_control": {"type": "ephemeral"}}],
        "messages": [{"role": "user" if m["role"] == "tool" else m["role"], "content": m["content"]} for m in messages],
    }
    data = _post_json(
        "https://api.anthropic.com/v1/messages",
        {"x-api-key": api_key, "anthropic-version": "2023-06-01"},
        payload,
    )
    text = "".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text")
    usage = data.get("usage", {})
    return LLMResponse(
        text=text,
        input_tokens=usage.get("input_tokens", 0) + usage.get("cache_read_input_tokens", 0),
        cached_tokens=usage.get("cache_read_input_tokens", 0),
        output_tokens=usage.get("output_tokens", 0),
    )


def _call_gemini(system_prompt: str, messages: list[dict], model: str) -> LLMResponse:
    api_key = os.environ["GEMINI_API_KEY"]
    contents = [
        {"role": "model" if m["role"] == "assistant" else "user", "parts": [{"text": str(m["content"])}]}
        for m in messages
    ]
    payload = {"systemInstruction": {"parts": [{"text": system_prompt}]}, "contents": contents}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    data = _post_json(url, {}, payload)
    text = data["candidates"][0]["content"]["parts"][0]["text"]
    usage = data.get("usageMetadata", {})
    return LLMResponse(
        text=text,
        input_tokens=usage.get("promptTokenCount", 0),
        cached_tokens=usage.get("cachedContentTokenCount", 0),
        output_tokens=usage.get("candidatesTokenCount", 0),
    )


def _call_openai(system_prompt: str, messages: list[dict], model: str) -> LLMResponse:
    api_key = os.environ["OPENAI_API_KEY"]
    oai_msgs = [{"role": "system", "content": system_prompt}] + [
        {"role": "user" if m["role"] == "tool" else m["role"], "content": str(m["content"])}
        for m in messages
    ]
    data = _post_json(
        "https://api.openai.com/v1/chat/completions",
        {"Authorization": f"Bearer {api_key}"},
        {"model": model, "messages": oai_msgs},
    )
    text = data["choices"][0]["message"]["content"]
    usage = data.get("usage", {})
    cached = usage.get("prompt_tokens_details", {}).get("cached_tokens", 0)
    return LLMResponse(
        text=text,
        input_tokens=usage.get("prompt_tokens", 0),
        cached_tokens=cached,
        output_tokens=usage.get("completion_tokens", 0),
    )
