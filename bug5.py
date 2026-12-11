# Penyebab: subtotal() hanya print, tidak return, sehingga mengembalikan None.
# None * 0.9 -> TypeError.
class Pesanan:
    def __init__(self, pembeli):
        self.pembeli = pembeli
        self.item = []

    def tambah(self, nama, harga, jumlah):
        self.item.append([nama, harga, jumlah])

    def subtotal(self):
        total = 0
        for nama, harga, jumlah in self.item:
            total += harga * jumlah
        print("Subtotal:", total)
        return total                         # perbaikan: return total


p = Pesanan("Citra")
p.tambah("Nasi Goreng", 15000, 2)
p.tambah("Es Teh", 4000, 1)
bayar = p.subtotal() * 0.9
print("Bayar setelah diskon:", bayar)
