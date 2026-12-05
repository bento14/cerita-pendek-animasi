#!/usr/bin/env python3
"""Lentera di Ujung Dermaga: write the short story to /output/entry.txt.

One original short story in Indonesian, 1000 characters or fewer, about
Pak Harun, an old fisherman who lights a lantern at the end of the pier
every dusk for ten years for the son who never came home from the sea -
until a storm blows the lantern out and a light answers from the sea.
"""

import os

PARAGRAPHS = (
    "Setiap senja, Pak Harun menyalakan lentera di ujung dermaga. Sepuluh tahun, tanpa pernah absen — untuk anaknya yang tak pernah pulang dari laut.",
    "Suatu malam badai memadamkan lentera itu. Pak Harun berlutut di kayu basah, melindungi api yang mati dengan kedua tangannya, dan menangis untuk pertama kalinya sejak hari kepergian itu.",
    "Lalu ia melihatnya: satu titik cahaya jauh di tengah laut, berkedip-kedip, menjawab.",
    "Cahaya itu mendekat. Perahu tua, layar robek, dan di haluan berdiri seorang lelaki yang wajahnya ia kenal meski sepuluh tahun telah mengubahnya.",
    "'Ayah,' kata lelaki itu, turun dari perahu. 'Setiap malam aku melihat lenteramu. Laut terlalu jauh untuk kupulangi — sampai badai malam ini mendorongku pulang.'",
    "Pak Harun memeluknya, basah kuyup dan gemetar. Di belakang mereka, lentera yang padam menyala sendiri — seolah laut akhirnya mengembalikan cahaya yang dipinjamnya sepuluh tahun.",
    "Sejak malam itu, dua lentera menyala di ujung dermaga — satu untuk laut, satu untuk pulang.",
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 1000


def validate(text):
    """The gate only accepts 1-1000 chars of real UTF-8 text."""
    if not text.strip():
        raise SystemExit("entry story is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry story is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    if text != text.strip():
        raise SystemExit("entry story has leading or trailing whitespace")
    text.encode("utf-8")
    return text


def clear_output_dir(path):
    """Remove only the contents of the output dir, never the directory itself."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        entry = os.path.join(path, name)
        if os.path.isfile(entry) or os.path.islink(entry):
            os.remove(entry)


def build_story(paragraphs):
    """Assemble the story from its paragraphs, joined by blank lines.

    Each paragraph is checked to be non-empty so a stray empty entry can
    never silently change the story text.
    """
    parts = []
    for paragraph in paragraphs:
        if not paragraph.strip():
            raise SystemExit("story paragraph is empty")
        parts.append(paragraph)
    return "\n\n".join(parts)


def main():
    story = validate(build_story(PARAGRAPHS))
    clear_output_dir(OUTPUT_DIR)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(story)


if __name__ == "__main__":
    main()
