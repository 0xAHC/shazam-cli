import asyncio
import sys
from pathlib import Path

from shazamio import Shazam


async def recognize(shazam: Shazam, path: Path) -> str:
    result = await shazam.recognize(str(path))
    track = result.get("track")
    if not track:
        return f"No match found for {path.name}"

    title = track.get("title", "Unknown")
    artist = track.get("subtitle", "Unknown")
    lines = [f"  Title: {title}", f" Artist: {artist}"]

    album = None
    for section in track.get("sections", []):
        for meta in section.get("metadata", []):
            if meta.get("title") == "Album":
                album = meta.get("text")
                break
        if album:
            break
    if album:
        lines.append(f"  Album: {album}")

    return "\n".join(lines)


async def main(files: list[Path]) -> int:
    shazam = Shazam()
    results = []
    any_miss = False

    for f in files:
        if not f.exists():
            results.append(f"File not found: {f}")
            any_miss = True
            continue
        out = await recognize(shazam, f)
        if out.startswith("No match"):
            any_miss = True
        results.append(out)

    print("\n\n".join(results))
    return 1 if any_miss else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: uv run main.py <audio_file> [audio_file ...]", file=sys.stderr)
        sys.exit(2)

    files = [Path(p) for p in sys.argv[1:]]
    sys.exit(asyncio.run(main(files)))
