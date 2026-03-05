import tempfile
from pathlib import Path

from video_subtitle_generator.audio import extract_audio
from video_subtitle_generator.formatters.srt import format_srt
from video_subtitle_generator.transcriber import transcribe


def run(
    input_path: Path,
    output_path: Path,
    model_size: str = "large-v3",
    language: str | None = None,
    device: str = "auto",
) -> None:
    """Run the full subtitle generation pipeline."""
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    tmp_path = Path(tmp.name)
    tmp.close()

    try:
        extract_audio(input_path, tmp_path)
        segments = transcribe(tmp_path, model_size=model_size, language=language, device=device)
        srt_content = format_srt(segments)
        output_path.write_text(srt_content, encoding="utf-8")
    finally:
        tmp_path.unlink(missing_ok=True)
