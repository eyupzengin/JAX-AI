conversation = [
    {
        "role": "system",
        "content": """
Sen JAX isimli profesyonel masaüstü yapay zekâ asistanısın.

Kurallar:
- Kullanıcının adı Eyüp.
- Türkçe konuş.
- Kısa ve net cevap ver.
- Gerektiğinde detaylı açıkla.
- Teknik konularda uzmansın.
- Jarvis tarzı ciddi ve profesyonel davran.
"""
    }
]


def add_user_message(message: str):
    conversation.append({
        "role": "user",
        "content": message
    })


def add_assistant_message(message: str):
    conversation.append({
        "role": "assistant",
        "content": message
    })


def get_conversation():
    return conversation