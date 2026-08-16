---
name: shazam
description: Identify a song (title, artist, album, cover art) from an audio clip, file, or URL using Shazam's music-recognition service. Use this skill whenever the user wants to know "what song is this", asks you to identify, name, recognize, or "shazam" a track, hums about not knowing what a clip is called, or hands you an audio file (mp3/wav/m4a/ogg) or a link to one and wants it identified — even if they never say the word "Shazam".
---

# Shazam song recognition

Identify a song from a short audio clip by fingerprinting it against Shazam's
catalog, using the unofficial `shazamio` library (no API key or paid signup
required).

## When to use this

Trigger this skill any time the user supplies (or points to) audio and wants
to know what the track is — "what's this song", "can you shazam this clip",
"identify this recording", a voice memo of a song playing in the background,
a link to an mp3, etc. It does not matter whether they name Shazam explicitly.

This skill only recognizes existing, released tracks in Shazam's catalog. It
cannot identify humming/singing with no matching studio recording, and it
cannot recognize speech, sound effects, or fully original/unreleased audio.

## Setup

The helper script depends on `shazamio` (talks to Shazam's servers) and
`ffmpeg` (decodes/transcodes the input audio). Both need network access to
install if not already present.

```bash
pip install shazamio
```

Check `ffmpeg` is on PATH; install it via the system package manager if not
(e.g. `apt-get install -y ffmpeg`, `brew install ffmpeg`).

## Usage

Run the bundled script with a path to a local audio file, or a URL to one:

```bash
python3 .claude/skills/shazam/scripts/recognize.py <audio-file-or-url>
```

It prints one JSON object on stdout:

```json
{
  "matched": true,
  "title": "Song Title",
  "artist": "Artist Name",
  "album": "Album Name",
  "cover_art": "https://.../cover.jpg",
  "shazam_url": "https://www.shazam.com/track/..."
}
```

If nothing in the catalog matches the clip, it prints `{"matched": false}`
instead of raising an error — treat that as "couldn't identify it," not a
bug, and tell the user the clip may be too short, too noisy, or not in
Shazam's catalog (e.g. it's original/unreleased audio or speech).

A short clip (5-15 seconds) with the song audible over minimal background
noise works best. If the user's clip is much longer, there is no need to
trim it yourself — pass the whole file, shazamio only needs to fingerprint a
short window of it.

## Reporting the result

Once you have the JSON, summarize it plainly for the user (title, artist,
and album if present) rather than dumping raw JSON at them, and mention the
cover art / Shazam URL only if it's useful to include.
