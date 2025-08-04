import openai
from openai import OpenAI
from app.core import app_settings

# openai.api_key = app_settings.api_key
# model = app_settings.model

client = OpenAI(api_key=app_settings.api_key)

# Chat function
def ask_question(message, history=[]):
    messages = history + [{"role": "user", "content": message}]
    response = client.chat.completions.create(
        model=app_settings.model,
        messages=messages
    )
    return response.choices[0].message.content

# def ask_question(message, history=[]):
#     messages = history + [{"role": "user", "content": message}]
#     response = openai.ChatCompletion.create(
#         model=model,
#         messages=messages
#     )
#     reply = response.choices[0].message["content"]
#     return reply
