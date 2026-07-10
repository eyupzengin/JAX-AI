from skills.time import get_time
from skills.desktop import open_program


def process_command(message: str):

    text = message.lower()

    if "saat" in text:
        return get_time()

    if "chrome" in text:
        return open_program("chrome")

    if "not defteri" in text:
        return open_program("not defteri")

    if "hesap makinesi" in text:
        return open_program("hesap makinesi")

    if "paint" in text:
        return open_program("paint")

    return None