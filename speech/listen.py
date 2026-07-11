import tempfile
from pathlib import Path

import sounddevice as sd
import soundfile as sf
from faster_whisper import WhisperModel


SAMPLE_RATE = 16_000
RECORD_SECONDS = 5

# CPU için hızlı ve makul doğrulukta.
# İlk kullanımda model indirilebilir.
model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8"
)


def listen() -> str:
    """Mikrofondan ses kaydeder ve Türkçe metne dönüştürür."""

    temp_path: Path | None = None

    try:
        print("Dinliyorum...")

        recording = sd.rec(
            int(RECORD_SECONDS * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="float32"
        )
        sd.wait()

        with tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False
        ) as temp_file:
            temp_path = Path(temp_file.name)

        sf.write(
            temp_path,
            recording,
            SAMPLE_RATE
        )

        segments, _ = model.transcribe(
            str(temp_path),
            language="tr",
            beam_size=1,
            vad_filter=True
        )

        text = " ".join(
            segment.text.strip()
            for segment in segments
        ).strip()

        return text

    except Exception as error:
        print(f"Mikrofon hatası: {error}")
        return ""

    finally:
        if temp_path and temp_path.exists():
            temp_path.unlink()


if __name__ == "__main__":
    result = listen()
    print(f"Algılanan metin: {result}")