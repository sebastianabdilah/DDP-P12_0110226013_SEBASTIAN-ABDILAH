# Penyebab: method kekurangan parameter self. es.harga_diskon(10) otomatis
# menjadi Menu.harga_diskon(es, 10), jadi argumen kedua = object es itu sendiri.
class Menu:
    def __init__(self, nama, harga):
        self.nama = nama
        self.harga = harga

    def harga_diskon(self, persen):          # perbaikan: tambah self
        return self.harga - self.harga * persen / 100


es = Menu("Es Teh", 4000)
print(es.harga_diskon(10))
