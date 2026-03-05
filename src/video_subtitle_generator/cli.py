import sys
from pathlib import Path

import click

from video_subtitle_generator.pipeline import run


@click.command()
@click.argument("input_file", type=click.Path(exists=True, path_type=Path))
@click.option("-o", "--output", type=click.Path(path_type=Path), default=None,
              help="Output .srt file path. Defaults to input filename with .srt extension.")
@click.option("--model", default="large-v3", show_default=True,
              help="Whisper model size (tiny, base, small, medium, large-v2, large-v3).")
@click.option("--language", default=None,
              help="Source language code (e.g. en, fr). Auto-detected if omitted.")
@click.option("--device", default="auto", show_default=True,
              type=click.Choice(["auto", "cpu", "cuda"], case_sensitive=False),
              help="Compute device.")
def main(input_file: Path, output: Path | None, model: str, language: str | None, device: str):
    """Generate an SRT subtitle file from a video or audio file."""
    if output is None:
        output = input_file.with_suffix(".srt")

    click.echo(f"Input:  {input_file}", err=True)
    click.echo(f"Output: {output}", err=True)
    click.echo(f"Model:  {model}  Device: {device}", err=True)

    try:
        run(input_file, output, model_size=model, language=language, device=device)
    except RuntimeError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)

    click.echo(f"Done. Subtitles written to {output}", err=True)
