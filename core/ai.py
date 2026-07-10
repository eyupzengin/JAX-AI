

from datetime import datetime

def get_response(user_input: str) -> str:
    ...
def get_response(user_input: str) -> str:
    text = user_input.lower()
    
    if "merhaba" in text:
        return "Merhaba Eyüp."
    elif "nasılsın" in text:
        return "İyiyim, Sistemlerim normal çalışıyor."
    elif "ismin ne" in text:
        return "Ben JAX."
    elif "saat kaç" in text:
        from datetime import datetime
    
        return f"Şu an saat: {datetime.now().strftime('%H:%M')}."
    else:
        return "Üzgünüm, bunu henüz bilmiyorum."
    