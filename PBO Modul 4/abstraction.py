from abc import ABC, abstractmethod
import math

# [Latihan 1.a] Abstract class Bentuk & abstract method luas(), keliling()
class Bentuk(ABC):
    @abstractmethod
    def luas(self):
        pass

    @abstractmethod
    def keliling(self):
        pass

# [Latihan 1.a] Subclass Lingkaran
class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return math.pi * (self.jari_jari ** 2)

    def keliling(self):
        return 2 * math.pi * self.jari_jari

# [Latihan 1.a] Subclass PersegiPanjang + [Latihan 1.d] parameter warna & info warna
class PersegiPanjang(Bentuk):
    def __init__(self, panjang, lebar, warna="Tidak ditentukan"): # [Latihan 1.d] tambah parameter warna
        self.panjang = panjang
        self.lebar = lebar
        self.warna = warna # [Latihan 1.d] simpan atribut warna

    def luas(self):
        return self.panjang * self.lebar

    def keliling(self):
        return 2 * (self.panjang + self.lebar)

    def info(self): # [Latihan 1.d] tampilkan warna dalam info objek
        return f"Persegi Panjang (Warna: {self.warna}, Panjang: {self.panjang}, Lebar: {self.lebar})"

# [Latihan 1.b] Tambah class Persegi dengan atribut sisi, luas(), dan keliling()
class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi ** 2

    def keliling(self):
        return 4 * self.sisi

if __name__ == "__main__":
    # [Latihan 1.a] Praktik contoh kode Lingkaran & PersegiPanjang
    lingkaran = Lingkaran(5)
    persegi_panjang = PersegiPanjang(4, 3, "Biru") # [Latihan 1.d] isi argumen warna

    print(f"Luas Lingkaran: {lingkaran.luas():.2f}")
    print(f"Keliling Lingkaran: {lingkaran.keliling():.2f}")
    print(persegi_panjang.info()) # [Latihan 1.d] tampilkan info warna
    print(f"Luas Persegi Panjang: {persegi_panjang.luas()}")
    print(f"Keliling Persegi Panjang: {persegi_panjang.keliling()}")

    # [Latihan 1.c] Instansiasi Persegi dan tampilkan luas & keliling dengan print()
    persegi = Persegi(6)
    print(f"Luas Persegi: {persegi.luas()}")
    print(f"Keliling Persegi: {persegi.keliling()}")