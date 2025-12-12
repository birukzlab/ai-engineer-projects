# brochure_generator/llm_client.py

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)


def openai_chat(model, system_prompt, user_prompt, response_format=None, stream=False):
    kwargs = {}
    if response_format:
        kwargs["response_format"] = response_format

    if stream:
        return client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            stream=True,
            **kwargs,
        )

    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        **kwargs,
    )
    return resp.choices[0].message.content
