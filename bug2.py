# Penyebab: nama method _init_ (satu underscore). Harus __init__ (dua underscore
# di kiri dan kanan). Python tidak mengenalinya, memakai __init__ bawaan yang
# tidak menerima argumen.
class Menu:
    def __init__(self, nama, harga):         # perbaikan: dua underscore
        self.nama = nama
        self.harga = harga


soto = Menu("Soto Betawi", 18000)
print(soto.nama)
