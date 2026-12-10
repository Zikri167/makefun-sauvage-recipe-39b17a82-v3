#!/usr/bin/env python3
"""Penulis entry Sauvage v3.

Program ini menyusun teks resep dari potongan paragraf yang tersimpan
di dalam kode, memeriksa panjangnya, lalu menuliskannya secara atomik
ke berkas keluaran yang diminta kompetisi.
"""

from pathlib import Path


OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 1000


def collect_paragraphs() -> list[str]:
    """Kembalikan paragraf-paragraf entry dalam urutan tampilnya."""
    opening = (
        "Sauvage-inspired blend, public notes only, not Dior's formula. "
        "20.00g at 20%; 0.01g scale, pipettes, strips."
    )
    formula = (
        "Top: Calabrian bergamot FCF 0.80g (20%). "
        "Heart: lavender oil 0.84g (21%), Sichuan pepper 10% in IPM 0.80g "
        "(20%; =0.08g oil), star anise 10% in IPM 0.12g (3%). "
        "Base: ambroxan powder 1.28g (32%), vanilla absolute 0.16g (4%). "
        "Concentrate 4.00g (10% = 1g oil + 9g IPM)."
    )
    procedure = (
        "Steps: 1) Ambroxan + 4.80g alcohol; shake till clear (never heat). "
        "2) Pipette vanilla, lavender, pepper, anise. "
        "3) Bergamot last; cap, shake 30s. "
        "4) Macerate 21 days dark, shake daily; strip-test d7/14/21. "
        "5) Add 11.20g alcohol (96% ethanol; 16g total) = 20g at 20%. "
        "Rest 7d, label date; 2-3 sprays."
    )
    caution = (
        "Safety: patch-test inner elbow 48h; wash off/stop if red/itchy. "
        "External only; avoid eyes; allergens (linalool/limonene) inside. "
        "FCF bergamot low-phototoxic; avoid sun on sprayed skin. "
        "Ethanol flammable: no flames/sparks; recap each step. "
        "Ventilate well. Store upright, cool, dark; keep from heat/children."
    )
    return [opening, formula, procedure, caution]


def build_entry_text() -> str:
    """Rangkai paragraf menjadi satu teks utuh dengan pemisah baris baru."""
    parts = collect_paragraphs()
    # Setiap paragraf harus terisi; paragraf kosong akan merusak urutan isi.
    for index, part in enumerate(parts, start=1):
        if not part.strip():
            raise ValueError(f"paragraf ke-{index} kosong")
    return "\n".join(parts)


def check_length(text: str) -> None:
    """Pastikan panjang teks berada dalam rentang yang diizinkan."""
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError(
            f"panjang teks {size} di luar rentang {MIN_CHARS}-{MAX_CHARS}"
        )
    # Penjaga tambahan: teks harus selamat bolak-balik lewat UTF-8
    # tanpa kehilangan satu pun karakter sebelum ditulis ke disk.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("teks berubah saat dikodekan ke UTF-8")


def write_atomically(destination: Path, text: str) -> None:
    """Tulis lewat berkas staging di folder yang sama, lalu ganti tujuan."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    staging = destination.with_name(destination.name + ".staging")
    payload = text.encode("utf-8")
    staging.write_bytes(payload)
    staging.replace(destination)


def main() -> None:
    entry_text = build_entry_text()
    check_length(entry_text)
    write_atomically(OUTPUT_PATH, entry_text)


if __name__ == "__main__":
    main()
