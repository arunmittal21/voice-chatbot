from openai import OpenAI
from app.core import app_settings
from collections.abc import Generator
import asyncio

client = OpenAI(api_key=app_settings.api_key)

def ask_llm(prompt: str) -> str|None:
    messages = [{"role": "user", "content": prompt}]
    response = client.chat.completions.create(
        model=app_settings.model,
        messages=messages # ignore
    )
    return response.choices[0].message.content

# def ask_llm_stream_async(prompt: str)->Generator[str, None, None]:
#     messages = [{"role": "user", "content": prompt}]
#     stream = client.chat.completions.create(
#         model=app_settings.model,
#         messages=messages,
#         stream=True
#     )
#     for chunk in stream:
#         delta = chunk.choices[0].delta
#         if "content" in delta:
#             yield delta.content

async def ask_llm_stream_async(prompt: str):
    loop = asyncio.get_event_loop()
    print (prompt)
    def sync_gen():
        print(f"Calling OpenAI with prompt: {prompt}")
        print(f"Using model: {app_settings.model}")
        print(f"API key starts with: {app_settings.api_key[:5]}...")  # just to confirm loading
        messages = [{"role": "user", "content": prompt}]
        return client.chat.completions.create(
            model=app_settings.model,
            messages=messages,
            stream=True
        )

    stream = await loop.run_in_executor(None, sync_gen)

    for chunk in stream:
        # print("Raw chunk:", chunk)  # full debug
        delta = chunk.choices[0].delta
        if delta.content:
            # print("Streaming token:", delta.content)
            yield delta.content
