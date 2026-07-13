import re


def parse_message(message: str):
    text = message.lower()

    # Klasör oluştur
    match = re.search(
        r"(.*?) adında klasör oluştur",
        text
    )

    if match:
        return {
            "action": "create_folder",
            "name": match.group(1).strip()
        }

    # Dosya oluştur
    match = re.search(
        r"(.*?) adında dosya oluştur",
        text
    )

    if match:
        return {
            "action": "create_file",
            "name": match.group(1).strip()
        }

    return None