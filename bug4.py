# Penyebab: jus.habis tanpa tanda kurung hanya merujuk object method (bukan
# memanggilnya). Object method selalu dianggap True, jadi if selalu masuk cabang
# "habis". print(jus.habis) mencetak <bound method ...>.
class Menu:
    def __init__(self, nama, stok):
        self.nama = nama
        self.stok = stok

    def habis(self):
        return self.stok == 0


jus = Menu("Jus Alpukat", 5)
if jus.habis():                              # perbaikan: panggil dengan ()
    print("Maaf,", jus.nama, "habis")
else:
    print("Silakan,", jus.nama, "tersedia")
print(jus.habis())
