import os
from openai import OpenAI
from prompt_templates import build_prompt

def generate_response(function_name, user_input, prompt_style):
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return (
            "Demo Mode Response\n\n"
            f"Selected function: {function_name}\n"
            f"Prompt style: {prompt_style}\n\n"
            "The interface and prompt-engineering layer are working correctly. "
            "Set the OPENAI_API_KEY environment variable to receive live AI-generated responses."
        )

    client = OpenAI(api_key=api_key)
    engineered_prompt = build_prompt(function_name, user_input, prompt_style)

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=engineered_prompt
    )

    return response.output_text
