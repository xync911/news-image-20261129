"""news-image-20261129: one image summing up 29 November 2026.

The front page (news.png, 1024x1024) covers the day in six stories:
Spain's right wins the snap election; Pakistan sends troops to Saudi
Arabia after Houthi attacks; Russia launches 162 drones at Ukraine;
two tankers hit mines in the Strait of Hormuz; El Nino floods kill 34
in Ecuador; Taiwan votes to scrap its nuclear-free policy.

This program only hands the finished page to the grader: it reads the
PNG next to this file and writes the same bytes to /output/entry.png.
"""
import os
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
ONE_MIB = 1024 * 1024


def build_entry():
    here = Path(__file__).resolve().parent
    source = here / "news.png"
    payload = source.read_bytes()
    if not payload.startswith(PNG_MAGIC):
        raise ValueError("news.png is not a PNG file")
    if len(payload) > ONE_MIB:
        raise ValueError(f"news.png is {len(payload)} bytes, over 1 MiB")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(payload)
    written = target.read_bytes()
    if written != payload:
        raise ValueError("entry.png differs from news.png")
    print(f"entry.png: {len(written)} bytes")


if __name__ == "__main__":
    build_entry()
