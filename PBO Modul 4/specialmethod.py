class Mahasiswa:
    # [Latihan 2.a] Constructor & atribut dasar
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    # [Latihan 2.a] Representasi string untuk print(obj)
    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    # [Latihan 2.b] Mengembalikan panjang nama mahasiswa
    def __len__(self):
        return len(self.nama)

    # [Latihan 2.c] Kesetaraan dua mahasiswa berdasarkan nilai (==)
    def __eq__(self, other):
        if isinstance(other, Mahasiswa):
            return self.nilai == other.nilai
        return NotImplemented

    # [Latihan 2.a] Perbandingan lebih besar (>)
    def __gt__(self, other):
        if isinstance(other, Mahasiswa):
            return self.nilai > other.nilai
        return NotImplemented

    # [Latihan 2.a] Penjumlahan (+)
    def __add__(self, other):
        if isinstance(other, Mahasiswa):
            return self.nilai + other.nilai
        return NotImplemented

    # [Latihan 2.a] Perkalian (*)
    def __mul__(self, faktor):
        if isinstance(faktor, (int, float)):
            return self.nilai * faktor
        return NotImplemented

if __name__ == "__main__":
    # [Latihan 2.d] Buat objek Mahasiswa
    m1 = Mahasiswa("Pouster", 80)
    m2 = Mahasiswa("Ahmad", 90)
    m3 = Mahasiswa("Budi", 80)

    # [Latihan 2.d] Tampilkan representasi string dengan print(obj)
    print(m1)
    print(m2)

    # [Latihan 2.b] Tampilkan panjang nama dengan len()
    print(f"Panjang nama {m1.nama}: {len(m1)}")

    # [Latihan 2.d] Perbandingan kesetaraan nilai menggunakan ==
    print(f"m1 == m3: {m1 == m3}")
    print(f"m1 == m2: {m1 == m2}")

    # [Latihan 2.a] Perbandingan >
    if m2 > m1:
        print(f"{m2.nama} memiliki nilai lebih tinggi")

    # [Latihan 2.d] Operasi matematika m1 + m2 dan m1 * 2
    print("Total nilai (m1 + m2):", m1 + m2)
    print("Nilai m1 x 2:", m1 * 2)

    # [Latihan 2.d] Urutkan dengan sorted(..., key=lambda x: x.nilai) tanpa __lt__
    list_mahasiswa = [m2, m1, m3]
    terurut = sorted(list_mahasiswa, key=lambda x: x.nilai)
    print("Urutan berdasarkan nilai:", [str(m) for m in terurut])