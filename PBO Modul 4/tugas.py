from abc import ABC, abstractmethod

# [Tugas 4] Custom exception PoinTidakValidError
class PoinTidakValidError(Exception):
    """Exception jika poin bernilai negatif."""
    pass

# [Tugas 1] Abstract class Pengguna dengan atribut nama & abstract method akses()
class Pengguna(ABC):
    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def akses(self):
        pass

# [Tugas 1] Class turunan Member dengan atribut poin & implementasi akses()
class Member(Pengguna):
    def __init__(self, nama, poin):
        super().__init__(nama)
        self.poin = poin

    def akses(self):
        status = "VIP" if self.poin >= 100 else "Reguler"
        return f"Hak akses {self.nama}: Member {status}"

    # [Tugas 2] __str__ menampilkan "Member: Nama - Poin: X"
    def __str__(self):
        return f"Member: {self.nama} - Poin: {self.poin}"

    # [Tugas 2] __add__ menjumlahkan poin dua member
    def __add__(self, other):
        if isinstance(other, Member):
            return self.poin + other.poin
        return NotImplemented

    # [Tugas 2] __len__ mengembalikan panjang nama
    def __len__(self):
        return len(self.nama)

# [Tugas 3 & Tugas 4] Input poin dengan penanganan ValueError, input kosong, dan PoinTidakValidError
def minta_poin(label):
    while True:
        raw = input(f"Masukkan poin {label}: ").strip()
        try:
            if raw == "": # [Tugas 3] Input kosong
                raise ValueError("Input poin tidak boleh kosong.")
            poin = int(raw) # [Tugas 3] Bukan angka memicu ValueError
            if poin < 0: # [Tugas 4] Poin < 0 memicu PoinTidakValidError
                raise PoinTidakValidError("Poin tidak boleh kurang dari 0!")
            return poin
        except ValueError as ve:
            if str(ve) == "Input poin tidak boleh kosong.":
                print("Error:", ve)
            else:
                print("Error: Input harus berupa angka bulat!")
        except PoinTidakValidError as pe: # [Tugas 4] Tangani custom exception
            print("Error:", pe)

if __name__ == "__main__":
    # [Tugas 5] Buat 2 objek Member (bisa uji input poin negatif saat diminta)
    nama1 = input("Nama Member 1: ").strip() or "Rizky"
    poin1 = minta_poin(nama1)

    nama2 = input("Nama Member 2: ").strip() or "Nabila"
    poin2 = minta_poin(nama2)

    m1 = Member(nama1, poin1)
    m2 = Member(nama2, poin2)

    # [Tugas 5] Tampilkan info member (print()), jumlah poin (m1 + m2), dan panjang nama (len(m1))
    print(m1)
    print(m1.akses())
    print(m2)
    print(m2.akses())
    print("Jumlah poin (m1 + m2):", m1 + m2)
    print("Panjang nama m1 (len(m1)):", len(m1))