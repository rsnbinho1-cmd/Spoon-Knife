#!/usr/bin/env python3
"""Identify a song from an audio file or URL using the unofficial ShazamIO library.

Usage:
    python3 recognize.py <path-to-audio-file-or-url>

Prints a single JSON object to stdout:
    {"matched": true, "title": ..., "artist": ..., "album": ..., "cover_art": ..., "shazam_url": ...}
    {"matched": false}

Requires: `pip install shazamio` and `ffmpeg` available on PATH (shazamio
uses it to decode/transcode whatever audio format it's given).
"""

import asyncio
import json
import sys
import tempfile
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

try:
    from shazamio import Shazam
except ImportError:
    print(
        json.dumps(
            {
                "matched": False,
                "error": "shazamio is not installed. Run: pip install shazamio",
            }
        )
    )
    sys.exit(1)


def is_url(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme in ("http", "https")


def download(url: str) -> str:
    """Download a remote audio file to a temp path and return that path."""
    suffix = Path(urlparse(url).path).suffix or ".audio"
    fd, tmp_path = tempfile.mkstemp(suffix=suffix)
    with open(fd, "wb") as out_file, urllib.request.urlopen(url) as response:
        out_file.write(response.read())
    return tmp_path


def extract_track_info(out: dict) -> dict:
    track = out.get("track")
    if not track:
        return {"matched": False}

    album = None
    for section in track.get("sections", []):
        if section.get("type") == "SONG":
            for meta in section.get("metadata", []):
                if meta.get("title") == "Album":
                    album = meta.get("text")
                    break
        if album:
            break

    return {
        "matched": True,
        "title": track.get("title"),
        "artist": track.get("subtitle"),
        "album": album,
        "cover_art": track.get("images", {}).get("coverart"),
        "shazam_url": track.get("url"),
    }


async def recognize(audio_path: str) -> dict:
    shazam = Shazam()
    out = await shazam.recognize(audio_path)
    return extract_track_info(out)


def describe_exception(exc: Exception) -> str:
    """Turn a raw exception into a message that tells the caller what actually
    went wrong, instead of collapsing every failure into the same vague text.

    This matters because the caller (and SKILL.md's instructions) treat a bare
    {"matched": false} as "genuinely not in Shazam's catalog" — so any failure
    that isn't that must say so clearly via this "error" field, not blend in.
    """
    name = type(exc).__name__

    # shazamio raises this when Shazam's HTTP response isn't JSON — in practice
    # that almost always means something between us and Shazam's servers
    # (a firewall, network policy, or outage) returned an error page instead
    # of letting the request through, not that the song was unrecognized.
    if name == "FailedDecodeJson":
        return (
            "Could not reach Shazam's recognition API (got a non-JSON response, "
            "likely blocked by a network/firewall policy or a Shazam-side outage). "
            "This is a connectivity problem, not evidence the song is unmatched."
        )

    if isinstance(exc, (TimeoutError, asyncio.TimeoutError)):
        return "Timed out waiting for Shazam's servers — check network connectivity and retry."

    if isinstance(exc, (ConnectionError, OSError)):
        return f"Network error while contacting Shazam: {exc}"

    return f"{name}: {exc}"


def main() -> int:
    if len(sys.argv) != 2:
        print(json.dumps({"matched": False, "error": "usage: recognize.py <audio-file-or-url>"}))
        return 1

    source = sys.argv[1]
    downloaded_path = None
    try:
        audio_path = download(source) if is_url(source) else source
        downloaded_path = audio_path if audio_path != source else None

        if not is_url(source) and not Path(source).is_file():
            print(json.dumps({"matched": False, "error": f"file not found: {source}"}))
            return 1

        result = asyncio.run(recognize(audio_path))
        print(json.dumps(result))
        return 0
    except Exception as exc:  # noqa: BLE001 - surface any failure as JSON, not a traceback
        print(json.dumps({"matched": False, "error": describe_exception(exc)}))
        return 1
    finally:
        if downloaded_path:
            Path(downloaded_path).unlink(missing_ok=True)


if __name__ == "__main__":
    sys.exit(main())
