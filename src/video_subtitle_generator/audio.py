import shutil
import subprocess
from pathlib import Path


def extract_audio(input_path: Path, output_path: Path) -> None:
    """Extract audio from a video file to a 16kHz mono WAV file."""
    if shutil.which("ffmpeg") is None:
        raise RuntimeError(
            "ffmpeg not found on PATH. Install it with: brew install ffmpeg (macOS) "
            "or apt install ffmpeg (Linux)"
        )

    result = subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i", str(input_path),
            "-ar", "16000",
            "-ac", "1",
            "-vn",
            str(output_path),
        ],
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg failed:\n{result.stderr}")
