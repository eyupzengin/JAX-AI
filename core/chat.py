from core.tool_selector import try_execute_tool
from ollama import chat

from core.memory import (
    add_assistant_message,
    add_user_message,
    get_conversation
)
from core.router import process_command


def ask_jax(message: str) -> str:
    tool_result = try_execute_tool(message)

    if tool_result:
       return tool_result
    command = process_command(message)

    if command:
        return command

    add_user_message(message)

    try:
        response = chat(
            model="qwen3",
            messages=get_conversation(),
            think=False,
            keep_alive="10m",
            options={
                "num_predict": 200,
                "temperature": 0.5
            }
        )

        answer = response["message"]["content"]
        add_assistant_message(answer)

        return answer

    except Exception as error:
        return f"Bir hata oluştu: {error}"