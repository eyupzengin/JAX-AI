import asyncio
import os
import tempfile

import edge_tts
from playsound import playsound


VOICE = "tr-TR-AhmetNeural"


async def _generate_speech(text: str, output_file: str) -> None:
    communicator = edge_tts.Communicate(text=text, voice=VOICE)
    await communicator.save(output_file)


def speak(text: str) -> None:
    """Verilen metni Türkçe olarak seslendirir."""

    temp_file = tempfile.NamedTemporaryFile(
        suffix=".mp3",
        delete=False
    )
    temp_path = temp_file.name
    temp_file.close()

    try:
        asyncio.run(_generate_speech(text, temp_path))
        playsound(temp_path)

    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)


if __name__ == "__main__":
    speak("JAX ses sistemi aktif. Dinliyorum Eyüp.")