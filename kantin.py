"""Class Kantin: menyimpan daftar menu dan pesanan."""
from pesanan import Pesanan


class Kantin:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_menu = []
        self.daftar_pesanan = []

    def tambah_menu(self, menu):
        self.daftar_menu.append(menu)

    def cari_menu(self, nama):
        for menu in self.daftar_menu:
            if menu.nama == nama:
                return menu
        return None

    def buat_pesanan(self, pembeli, mahasiswa):
        nomor = len(self.daftar_pesanan) + 1
        pesanan = Pesanan(nomor, pembeli, mahasiswa)
        self.daftar_pesanan.append(pesanan)
        return pesanan

    def pendapatan(self):
        total = 0
        for pesanan in self.daftar_pesanan:
            total += pesanan.total()
        return total

    def terlaris(self):
        # ">" (bukan ">=") menjaga menu yang lebih dulu menang saat seri
        terbaik = self.daftar_menu[0]
        for menu in self.daftar_menu:
            if menu.terjual > terbaik.terjual:
                terbaik = menu
        return terbaik

    def menu_habis(self):
        habis = []
        for menu in self.daftar_menu:
            if menu.sisa_stok() == 0:
                habis.append(menu.nama)
        return habis
