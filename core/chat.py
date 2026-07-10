from ollama import chat

from core.memory import (
    add_assistant_message,
    add_user_message,
    get_conversation
)

from core.router import process_command


def ask_jax(message: str) -> str:

    # Önce komut mu diye kontrol et
    command = process_command(message)

    if command:
        return command

    # Komut değilse yapay zekâya gönder
    add_user_message(message)

    try:
        response = chat(
            model="qwen3",
            messages=get_conversation()
        )

        answer = response["message"]["content"]

        add_assistant_message(answer)

        return answer

    except Exception as e:
        return str(e)