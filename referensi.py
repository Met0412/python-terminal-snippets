import time
import os

# ==============================
# ANSI COLOR CODES
# ==============================
RESET   = "\033[0m"
MERAH   = "\033[31m"
HIJAU   = "\033[32m"
KUNING  = "\033[33m"
BIRU    = "\033[34m"
CYAN    = "\033[36m"
MAGENTA = "\033[35m"
BOLD    = "\033[1m"


# ==============================
# KECEPATAN MENGETIK
# ==============================
MENGETIK = 0.05  # detik per huruf (lebih kecil = lebih cepat)


# ==============================
# TYPING EFFECT
# ==============================
# Mencetak teks satu huruf per huruf dengan warna
# Contoh: ketikan("Halo!", HIJAU)
def ketikan(teks, warna=RESET):
    for huruf in teks:
        print(warna + huruf + RESET, end="", flush=True)
        time.sleep(MENGETIK)
    print()


# ==============================
# CLEAR SCREEN
# ==============================
# Membersihkan layar terminal (support Windows & Linux/Mac)
# Contoh: clear()
def clear():
    os.system("cls" if os.name == "nt" else "clear")


# ==============================
# GARIS PEMISAH
# ==============================
# Mencetak garis panjang sebagai pemisah
# Contoh: garis(CYAN)
def garis(warna=CYAN):
    ketikan("=" * 35, warna)


# ==============================
# HEADER / BANNER
# ==============================
# Mencetak judul dengan garis di atas dan bawah
# Contoh: header("PROGRAM UTAMA", KUNING)
def header(judul, warna=CYAN):
    garis(warna)
    ketikan(f"  {judul}", warna)
    garis(warna)


# ==============================
# INPUT VALIDASI ANGKA
# ==============================
# Memastikan user hanya bisa input angka
# Contoh: nilai = minta_angka("Masukan nilai: ")
def minta_angka(pesan="Masukan angka: ", warna=CYAN):
    while True:
        try:
            return float(input(BOLD + warna + pesan + RESET))
        except ValueError:
            ketikan("Itu bukan angka! Coba lagi", MERAH)


# ==============================
# POLA REPEAT / PENGULANGAN
# ==============================
# Menanyakan apakah user ingin mengulang program
# Mengembalikan "yes" atau "no"
# Contoh:
#   jawaban = tanya_ulang()
#   if jawaban == "no":
#       break
def tanya_ulang(pesan="Mau mengulangi? (yes/no): "):
    jawaban = input(MAGENTA + "\n" + pesan + RESET).lower()

    while jawaban not in ("yes", "no"):
        ketikan("Input tidak dikenali. Ketik (yes/no): ", MERAH)
        jawaban = input(MAGENTA + "Ketik (yes/no): " + RESET).lower()

    return jawaban


# ==============================
# PAUSE / JEDA MANUAL
# ==============================
# Menghentikan program, lanjut saat user tekan Enter
# Contoh: jeda()
def jeda():
    input(KUNING + "\nTekan Enter untuk melanjutkan..." + RESET)


# ==============================
# PAUSE / JEDA OTOMATIS
# ==============================
# Menghentikan program otomatis selama X detik
# Contoh: jeda_otomatis(2)
def jeda_otomatis(detik=2):
    time.sleep(detik)


# ==============================
# INPUT TEKS (TIDAK BOLEH KOSONG)
# ==============================
# Memastikan user tidak bisa input kosong
# Contoh: nama = minta_teks("Masukan nama: ")
def minta_teks(pesan="Masukan teks: ", warna=CYAN):
    while True:
        nilai = input(BOLD + warna + pesan + RESET)
        if nilai.strip() == "":
            ketikan("Input tidak boleh kosong! Coba lagi", MERAH)
        else:
            return nilai


# ==============================
# PILIHAN MENU
# ==============================
# Menampilkan menu dan memvalidasi pilihan user
# Contoh: pilihan = minta_pilihan(["1", "2", "3"])
def minta_pilihan(pilihan_valid, pesan="Pilih menu: ", warna=KUNING):
    while True:
        nilai = input(BOLD + warna + pesan + RESET)
        if nilai in pilihan_valid:
            return nilai
        ketikan(f"Pilihan tidak valid! Harus {'/'.join(pilihan_valid)}", MERAH)


# ==============================
# KONFIRMASI (yes/no)
# ==============================
# Menanyakan konfirmasi user, mengembalikan True/False
# Contoh: if konfirmasi("Yakin ingin hapus?"):
def konfirmasi(pesan="Yakin? (yes/no): "):
    jawaban = input(MAGENTA + "\n" + pesan + RESET).lower()
    while jawaban not in ("yes", "no"):
        ketikan("Ketik yes atau no!", MERAH)
        jawaban = input(MAGENTA + "Ketik (yes/no): " + RESET).lower()
    return jawaban == "yes"


# ==============================
# LOADING EFFECT
# ==============================
# Menampilkan animasi loading dengan titik-titik
# Contoh: loading("Memuat data", 3)
def loading(pesan="Memuat", durasi=3):
    print(KUNING + BOLD + pesan, end="", flush=True)
    for _ in range(durasi):
        time.sleep(0.5)
        print(KUNING + "." + RESET, end="", flush=True)
    print()


# ==============================
# CONTOH PENGGUNAAN
# ==============================
if __name__ == "__main__":
    clear()
    header("REFERENSI SNIPPET", CYAN)
    ketikan("Semua fungsi siap digunakan!", HIJAU)
    loading("Memuat contoh", 3)
    ketikan("\nImport ke project lain dengan:", KUNING)
    ketikan("from referensi import *", MAGENTA)
    jeda()
