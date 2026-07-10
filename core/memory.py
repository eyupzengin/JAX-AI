import json
from pathlib import Path
from typing import Dict, List


MEMORY_FILE = Path("data/conversation.json")

SYSTEM_PROMPT = """
Sen JAX isimli profesyonel bir masaüstü yapay zekâ asistanısın.

Kurallar:
- Kullanıcının adı Eyüp.
- Türkçe konuş.
- Kısa, net ve profesyonel cevaplar ver.
- Gerektiğinde konuyu ayrıntılı açıkla.
- Bilmediğin bilgileri uydurma.
- Teknik konularda yardımcı ol.
- Ciddi ve kontrollü bir karaktere sahip ol.
""".strip()


def create_default_conversation() -> List[Dict[str, str]]:
    return [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]


def load_conversation() -> List[Dict[str, str]]:
    """Kaydedilmiş konuşmayı dosyadan yükler."""

    MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not MEMORY_FILE.exists():
        return create_default_conversation()

    try:
        with MEMORY_FILE.open("r", encoding="utf-8") as file:
            conversation = json.load(file)

        if not isinstance(conversation, list):
            return create_default_conversation()

        return conversation

    except (json.JSONDecodeError, OSError):
        return create_default_conversation()


conversation = load_conversation()


def save_conversation() -> None:
    """Konuşma geçmişini JSON dosyasına kaydeder."""

    MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    with MEMORY_FILE.open("w", encoding="utf-8") as file:
        json.dump(
            conversation,
            file,
            ensure_ascii=False,
            indent=4
        )


def add_user_message(message: str) -> None:
    conversation.append(
        {
            "role": "user",
            "content": message
        }
    )
    save_conversation()


def add_assistant_message(message: str) -> None:
    conversation.append(
        {
            "role": "assistant",
            "content": message
        }
    )
    save_conversation()


def get_conversation() -> List[Dict[str, str]]:
    return conversation


def clear_memory() -> None:
    """Tüm konuşma geçmişini siler ve başlangıç durumuna döner."""

    conversation.clear()
    conversation.extend(create_default_conversation())
    save_conversation()