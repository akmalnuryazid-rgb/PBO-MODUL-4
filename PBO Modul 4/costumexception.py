# [Latihan 4.a] Custom exception dasar
class UmurTidakValidError(Exception):
    """Kesalahan untuk umur yang tidak masuk akal."""
    pass

# [Latihan 4.b] Custom exception jika umur < 5
class UmurTerlaluMudaError(UmurTidakValidError):
    """Kesalahan jika umur kurang dari 5 tahun."""
    pass

# [Latihan 4.c] Custom exception jika umur > 100
class UmurTerlaluTuaError(UmurTidakValidError):
    """Kesalahan jika umur lebih dari 100 tahun."""
    pass

# [Latihan 4.e] Custom exception jika umur < 18 saat daftar akun
class AkunTidakDiizinkanError(Exception):
    """Kesalahan jika umur di bawah 18 tahun."""
    pass

def set_umur(umur):
    if umur < 0:
        raise UmurTidakValidError("Umur tidak boleh negatif!") # [Latihan 4.a]
    if umur < 5:
        raise UmurTerlaluMudaError("Umur terlalu muda (minimal 5 tahun).") # [Latihan 4.b]
    if umur > 100:
        raise UmurTerlaluTuaError("Umur terlalu tua (maksimal 100 tahun).") # [Latihan 4.c]
    return umur

# [Latihan 4.e] Fungsi daftar_akun(umur) minimal 18 tahun
def daftar_akun(umur):
    set_umur(umur)
    if umur < 18:
        raise AkunTidakDiizinkanError("Umur minimal untuk mendaftar akun adalah 18 tahun.")
    return f"Akun dengan umur {umur} berhasil didaftarkan."

if __name__ == "__main__":
    # [Latihan 4.d] Loop input umur berkali-kali hingga valid
    while True:
        try:
            u = int(input("Masukkan umur: "))
            umur = set_umur(u)
        except ValueError:
            print("Input harus berupa bilangan bulat!")
        except (UmurTerlaluMudaError, UmurTerlaluTuaError, UmurTidakValidError) as e:
            print("Kesalahan:", e)
        else:
            print("Umur berhasil disimpan:", umur)
            break

    # [Latihan 4.e] Uji fungsi daftar_akun(umur)
    for test_umur in [16, 20]:
        try:
            print(daftar_akun(test_umur))
        except AkunTidakDiizinkanError as e:
            print("Pendaftaran gagal:", e)