from dataclasses import dataclass
from pathlib import Path


@dataclass
class Segment:
    start: float
    end: float
    text: str


def transcribe(
    audio_path: Path,
    model_size: str = "large-v3",
    language: str | None = None,
    device: str = "auto",
) -> list[Segment]:
    """Transcribe audio using faster-whisper. Returns a list of timed segments."""
    from faster_whisper import WhisperModel

    model = WhisperModel(model_size, device=device, compute_type="auto")
    segments, _ = model.transcribe(str(audio_path), language=language)

    return [Segment(start=s.start, end=s.end, text=s.text.strip()) for s in segments]
