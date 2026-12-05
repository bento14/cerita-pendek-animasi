#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI -- "Bunga di Retakan Kota".

Menulis satu cerita pendek orisinal berbahasa Indonesia (<=1000 karakter)
ke /output/entry.txt.
"""
import os

STORY = """Kirana menanam bunga di retakan kota. Di sela trotoar, di dinding bus tua, di celah aspal depan rumah sakit, ia menyelipkan biji, lalu menyiramnya dengan sisa air minumnya.

Orang-orang menertawakannya. "Bunga tidak tumbuh di beton," kata mereka.

Kirana hanya tersenyum. Di kamar lantai tiga, adiknya, Bimo, menatap langit dari jendela. "Kalau bunganya mekar, aku boleh pulang, ya, Kak?"

Seminggu kemudian, hujan turun semalaman. Pagi harinya, dari celah aspal tepat di bawah jendela Bimo, sebatang bunga matahari menerobos ke atas, kuningnya menyala seperti matahari kecil yang tersesat.

Bimo tertawa — pertama kalinya setelah berbulan-bulan.

Kirana memetik satu kelopak dan menyelipkannya di telinga adiknya. "Lihat," bisiknya. "Kota ini akhirnya belajar berbunga."

Di atas mereka, langit membiru seolah ikut tersenyum."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"Wrote /output/entry.txt ({len(STORY)} chars)")

if __name__ == "__main__":
    main()
