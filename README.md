# shazam-cli

Identify songs from audio files using Shazam's recognition engine. No microphone needed.

## Install

Requires [uv](https://docs.astral.sh/uv/) and Python 3.13.

```bash
git clone https://github.com/0xAHC/shazam-cli.git
cd shazam-cli
uv sync
```

## Usage

```bash
uv run main.py <audio_file> [audio_file ...]
```

Supports mp3, wav, m4a, ogg, flac.

### Example

```
$ uv run main.py song.m4a
  Title: Sadeness
 Artist: Enigma
  Album: Love Sensuality Devotion: The Greatest Hits
```

Multiple files are separated by a blank line. Unrecognized files print `No match found for <filename>`.

## Exit codes

| Code | Meaning |
|------|---------|
| 0 | All files matched |
| 1 | One or more files had no match |
| 2 | Usage error |
