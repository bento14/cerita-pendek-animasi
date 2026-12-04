#!/usr/bin/env python3
"""Pemotong Bayangan: write the short story to /output/entry.txt.

One original short story in Indonesian, 1000 characters or fewer, about
Mbok Lastri, an old woman who cuts shadows off the alley walls with silver
scissors and keeps them in glass jars - until her own shadow disappears.
"""

import os

PARAGRAPHS = (
    "Setiap senja, Mbok Lastri memotong bayangan dari dinding gang dengan gunting perak dan menyimpannya dalam botol kaca. Bayangan tukang bakso yang pindah ke kota. Bayangan anak-anak yang telah pergi. Botol-botol itu berjejer di rak kayu, bergetar pelan tiap kali seseorang merindukan rumah.",
    "Suatu malam, bayangannya sendiri hilang. Tak ada di lantai, tak ada di dinding. Mbok Lastri mengikuti jejak cahaya: kunang-kunang di tepi sungai.",
    "Di bawah pohon beringin, berdiri bayangan lelaki tua memegang payung, menunggu, seperti dulu, setiap kali hujan turun.",
    "'Pak Darma,' bisiknya.",
    "Bayangan itu menoleh dan tersenyum. Mbok Lastri membuka botol terakhir—bayangan suaminya yang ia simpan dua puluh tahun—dan melepaskannya. Bayangan itu melayang, menyatu dengan lelaki di tepi sungai, lalu keduanya naik ke langit dan menjadi bintang-bintang baru.",
    "Sejak malam itu, Mbok Lastri tak lagi memotong bayangan. Ia duduk di beranda, menonton bintang, dan untuk pertama kalinya, tak takut gelap.",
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
