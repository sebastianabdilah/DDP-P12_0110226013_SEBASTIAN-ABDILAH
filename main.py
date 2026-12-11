"""Kantin Digital - program utama Praktikum 12."""
import random
from menu import Menu, rupiah
from kantin import Kantin

# ===== Isi dengan data Anda =====
NIM = "0110226118"
NAMA_PANGGILAN = "Christian Soya Niron"
# ================================
A = int(NIM[-1]) if NIM[-1] != "0" else 10
B = int(NIM[-2:]) if int(NIM[-2:]) >= 10 else int(NIM[-2:]) + 10
SEED = int(NIM)

DATA_MENU = [("Nasi Goreng", 15000), ("Mie Ayam", 13000), ("Soto Betawi", 18000),
             ("Gado-gado", 12000), ("Es Teh", 4000), ("Jus Alpukat", 10000)]
PEMBELI = [("Aisyah", True), ("Pak Rahmat", False), ("Bima", True),
           ("Bu Sari", False), ("Citra", True)]


def siapkan(seed):
    """Membuat kantin dan mengisi menu dengan stok acak 3-8."""
    random.seed(seed)
    kantin = Kantin("Dapur NF")
    for nama, harga in DATA_MENU:
        kantin.tambah_menu(Menu(nama, harga, random.randint(3, 8)))
    return kantin


def simulasi(kantin):
    """Lima pembeli memesan 1-3 item acak, masing-masing 1-3 porsi."""
    ditolak = 0
    for pembeli, mahasiswa in PEMBELI:
        p = kantin.buat_pesanan(pembeli, mahasiswa)
        for _ in range(random.randint(1, 3)):
            menu = random.choice(kantin.daftar_menu)
            jumlah = random.randint(1, 3)
            if not p.tambah(menu, jumlah):
                ditolak += 1
    return ditolak


def main():
    kantin = siapkan(SEED)
    print("=== MENU PAGI INI ===")
    for menu in kantin.daftar_menu:
        print(menu)

    ditolak = simulasi(kantin)

    # Pesanan Anda sendiri
    saya = kantin.buat_pesanan(NAMA_PANGGILAN, True)
    for nama, jumlah in [("Nasi Goreng", A % 3 + 1), ("Es Teh", 2), ("Jus Alpukat", B % 4 + 1)]:
        menu = kantin.cari_menu(nama)
        if not saya.tambah(menu, jumlah):
            print("Maaf,", nama, "tinggal", menu.sisa_stok(), "porsi")
            ditolak += 1

    print("\n=== STRUK ===")
    for p in kantin.daftar_pesanan:
        print(p.struk())

    print("\n=== LAPORAN", kantin.nama, "===")
    print("Jumlah pesanan :", len(kantin.daftar_pesanan))
    print("Item ditolak   :", ditolak)
    print("Pendapatan     :", rupiah(kantin.pendapatan()))
    terlaris = kantin.terlaris()
    print("Terlaris       :", terlaris.nama, "-", terlaris.terjual, "porsi")
    print("Menu habis     :", kantin.menu_habis())

    print("\n=== SISA STOK ===")
    for menu in kantin.daftar_menu:
        print(menu)


if __name__ == "__main__":
    main()
