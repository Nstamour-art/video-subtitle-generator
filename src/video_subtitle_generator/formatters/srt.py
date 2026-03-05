from video_subtitle_generator.transcriber import Segment


def _seconds_to_srt_timecode(seconds: float) -> str:
    """Convert float seconds to SRT timecode format: HH:MM:SS,mmm"""
    millis = round(seconds * 1000)
    hours, millis = divmod(millis, 3_600_000)
    minutes, millis = divmod(millis, 60_000)
    secs, millis = divmod(millis, 1_000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def format_srt(segments: list[Segment]) -> str:
    """Format a list of segments as an SRT subtitle string."""
    blocks = []
    for i, seg in enumerate(segments, start=1):
        start = _seconds_to_srt_timecode(seg.start)
        end = _seconds_to_srt_timecode(seg.end)
        blocks.append(f"{i}\n{start} --> {end}\n{seg.text}\n")
    return "\n".join(blocks)
