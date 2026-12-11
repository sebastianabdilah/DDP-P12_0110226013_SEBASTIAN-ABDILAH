"""Class Pesanan untuk kantin Dapur NF."""
from menu import rupiah


class Pesanan:
    DISKON_MAHASISWA = 0.1

    def __init__(self, nomor, pembeli, mahasiswa):
        self.nomor = nomor
        self.pembeli = pembeli
        self.mahasiswa = mahasiswa
        self.item = []  # berisi [menu, jumlah]

    def tambah(self, menu, jumlah):
        if menu.kurangi_stok(jumlah):
            self.item.append([menu, jumlah])
            return True
        return False

    def subtotal(self):
        total = 0
        for menu, jumlah in self.item:
            total += menu.harga * jumlah
        return total

    def diskon(self):
        if self.mahasiswa:
            return round(self.subtotal() * self.DISKON_MAHASISWA)
        return 0

    def total(self):
        return self.subtotal() - self.diskon()

    def struk(self):
        status = "mahasiswa" if self.mahasiswa else "umum"
        daftar_baris = ["Pesanan #" + str(self.nomor) + " - " + self.pembeli + " (" + status + ")"]
        for menu, jumlah in self.item:
            daftar_baris.append("  " + menu.nama + " x" + str(jumlah) + " = "
                                + rupiah(menu.harga * jumlah))
        daftar_baris.append("  Subtotal: " + rupiah(self.subtotal()))
        daftar_baris.append("  Diskon  : " + rupiah(self.diskon()))
        daftar_baris.append("  Total   : " + rupiah(self.total()))
        return "\n".join(daftar_baris)

    def batal(self):
        """Bonus: kembalikan stok semua item lalu kosongkan item."""
        for menu, jumlah in self.item:
            menu.tambah_stok(jumlah)
        self.item = []


if __name__ == "__main__":
    from menu import Menu
    nasi = Menu("Nasi Goreng", 15000, 5)
    teh = Menu("Es Teh", 4000, 1)

    p = Pesanan(1, "Aisyah", True)
    assert p.tambah(nasi, 2) is True
    assert p.tambah(teh, 2) is False          # stok kurang
    assert p.tambah(teh, 1) is True
    assert p.subtotal() == 34000
    assert p.diskon() == 3400
    assert p.total() == 30600
    assert nasi.sisa_stok() == 3 and teh.sisa_stok() == 0

    u = Pesanan(2, "Pak Rahmat", False)
    u.tambah(nasi, 1)
    assert u.diskon() == 0 and u.total() == 15000

    p.batal()
    assert nasi.sisa_stok() == 4 and teh.sisa_stok() == 1 and p.item == []
    print(u.struk())
    print("Semua uji pesanan.py lolos")
