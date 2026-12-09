# [Latihan 3.a] Fungsi operasi aritmatika pembagian & perkalian
def operasi():
    print("=== Operasi Matematika Aman ===")
    print("Pilih operasi:")
    print("1. Pembagian")
    print("2. Perkalian")

    pilihan = input("Masukkan pilihan (1/2): ").strip()
    x = input("Masukkan angka pertama: ").strip()
    y = input("Masukkan angka kedua: ").strip()

    try:
        # [Latihan 3.b] Pesan khusus jika input string kosong / tekan Enter
        if pilihan == "":
            raise ValueError("Pilihan operasi tidak boleh kosong (jangan tekan Enter saja).")
        if x == "" or y == "":
            raise ValueError("Input angka tidak boleh kosong (ada input yang dikosongkan).")

        # [Latihan 3.a] Konversi angka & validasi pilihan
        a = float(x)
        b = float(y)

        # [Latihan 3.c] Validasi hanya angka positif; jika negatif tampilkan error
        if a < 0 or b < 0:
            raise ValueError("Hanya angka positif yang diperbolehkan. Angka negatif tidak valid.")

        if pilihan == "1":
            hasil = a / b  # [Latihan 3.a] Bisa memunculkan ZeroDivisionError
        elif pilihan == "2":
            hasil = a * b
        else:
            raise ValueError("Pilihan operasi tidak valid. Gunakan 1 atau 2.")

    # [Latihan 3.a] Penanganan exception
    except ValueError as ve:
        print("Input salah:", ve)
    except ZeroDivisionError:
        print("Penyebut tidak boleh nol pada operasi pembagian!")
    except Exception as e:
        print("Terjadi kesalahan:", e)

    # [Latihan 3.d] Blok else hanya berjalan jika tidak ada exception
    else:
        print(f"Hasil operasi: {hasil}")

    # [Latihan 3.e] Blok finally selalu menampilkan pesan ini
    finally:
        print("Selesai memproses input.")

if __name__ == "__main__":
    operasi()