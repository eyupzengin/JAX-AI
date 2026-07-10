from datetime import datetime

def get_time():
    return f"Şu an saat {datetime.now().strftime('%H:%M')}"

