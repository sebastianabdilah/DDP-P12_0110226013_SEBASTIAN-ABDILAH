"""Class Menu untuk kantin Dapur NF."""


def rupiah(angka):
    """Mengubah 15000 menjadi 'Rp15.000'."""
    return "Rp" + f"{angka:,}".replace(",", ".")


class Menu:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self._stok = stok
        self.terjual = 0

    def sisa_stok(self):
        return self._stok

    def tersedia(self, jumlah):
        return 0 < jumlah <= self._stok

    def kurangi_stok(self, jumlah):
        if not self.tersedia(jumlah):
            return False
        self._stok -= jumlah
        self.terjual += jumlah
        return True

    def tambah_stok(self, jumlah):
        """Bonus: dipakai saat pesanan dibatalkan."""
        self._stok += jumlah
        self.terjual -= jumlah

    def __str__(self):
        return self.nama + " " + rupiah(self.harga) + " (stok " + str(self._stok) + ")"


if __name__ == "__main__":
    m = Menu("Es Teh", 4000, 5)
    assert rupiah(15000) == "Rp15.000"
    assert str(m) == "Es Teh Rp4.000 (stok 5)"
    assert m.kurangi_stok(2) is True and m.sisa_stok() == 3 and m.terjual == 2
    assert m.kurangi_stok(4) is False and m.sisa_stok() == 3 and m.terjual == 2
    assert m.tersedia(0) is False
    m.tambah_stok(2)
    assert m.sisa_stok() == 5 and m.terjual == 0
    print("Semua uji menu.py lolos")
