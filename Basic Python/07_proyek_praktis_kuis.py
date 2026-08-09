# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

# ============================================
# PROYEK PRAKTIS: Aplikasi Kuis Sederhana
# Menggabungkan konsep: fungsi, list, dict, kondisional, perulangan
# ============================================

import random

# --- Database Soal (List of Dictionaries) ---
soal_database = [
    {
        "pertanyaan": "Apa ibu kota Indonesia?",
        "pilihan": ["Jakarta", "Surabaya", "Bandung", "Medan"],
        "jawaban_benar": 0   # index dari jawaban benar (Jakarta)
    },
    {
        "pertanyaan": "Berapa hasil dari 7 × 8?",
        "pilihan": ["54", "56", "58", "62"],
        "jawaban_benar": 1   # 56
    },
    {
        "pertanyaan": "Planet terbesar di tata surya?",
        "pilihan": ["Saturnus", "Neptunus", "Jupiter", "Uranus"],
        "jawaban_benar": 2   # Jupiter
    },
    {
        "pertanyaan": "Bahasa pemrograman yang diciptakan oleh Guido van Rossum?",
        "pilihan": ["Java", "C++", "Python", "Ruby"],
        "jawaban_benar": 2   # Python
    },
    {
        "pertanyaan": "HTML adalah singkatan dari?",
        "pilihan": [
            "Hyper Text Markup Language",
            "High Tech Modern Language",
            "Hyper Transfer Markup Language",
            "Home Tool Markup Language"
        ],
        "jawaban_benar": 0   # Hyper Text Markup Language
    }
]


# --- Fungsi-Fungsi ---

def tampilkan_header():
    """Menampilkan header aplikasi"""
    print("\n" + "=" * 50)
    print("       🎮 APLIKASI KUIS INTERAKTIF")
    print("=" * 50)


def tampilkan_soal(soal, nomor):
    """Menampilkan soal dan pilihan jawaban"""
    print(f"\n📝 Soal {nomor}: {soal['pertanyaan']}")
    for idx, pilihan in enumerate(soal["pilihan"]):
        print(f"   [{idx}] {pilihan}")


def ambil_jawaban():
    """Mengambil input jawaban dari user"""
    while True:
        try:
            jawaban = int(input("\n👉 Masukkan nomor jawaban (0-3): "))
            if 0 <= jawaban <= 3:
                return jawaban
            print("   ⚠️ Masukkan angka 0-3!")
        except ValueError:
            print("   ⚠️ Itu bukan angka! Masukkan 0-3.")


def cek_jawaban(jawaban_user, jawaban_benar):
    """Memeriksa apakah jawaban benar atau salah"""
    if jawaban_user == jawaban_benar:
        return True, "✅ BENAR! Hebat!"
    else:
        return False, f"❌ SALAH! Jawaban yang benar adalah {jawaban_benar}."


def tampilkan_hasil(skor, total):
    """Menampilkan hasil akhir kuis"""
    persentase = (skor / total) * 100

    print("\n" + "-" * 50)
    print("       📊 HASIL KUIS")
        print("-" * 50)
    print(f"   Skor: {skor}/{total} ({persentase:.0f}%)")

    if persentase >= 80:
        grade = "A - Luar Biasa! 🌟"
    elif persentase >= 60:
        grade = "B - Bagus! 👍"
    elif persentase >= 40:
        grade = "C - Cukup 💪"
    else:
        grade = "D - Perlu Belajar Lagi 📚"

    print(f"   Grade: {grade}")
    print("-" * 50)


def main():
    """Fungsi utama - menjalankan kuis"""
    tampilkan_header()
    print("   Jawab setiap soal dengan memasukkan nomor (0-3)")
    print("   Selamat mengerjakan! 🍀")

    skor = 0
    total_soal = len(soal_database)

    for i, soal in enumerate(soal_database, 1):
        tampilkan_soal(soal, i)
        jawaban_user = ambil_jawaban()
        benar, pesan = cek_jawaban(jawaban_user, soal["jawaban_benar"])

        if benar:
            skor += 1
        print(f"   {pesan}")

    # Tampilkan hasil akhir
    tampilkan_hasil(skor, total_soal)


# --- Jalankan Aplikasi ---
if __name__ == "__main__":
    main()
