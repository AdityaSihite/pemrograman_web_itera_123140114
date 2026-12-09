"""Program utama untuk menguji modul math_operations."""

# Cara impor 1: Mengimpor seluruh modul
import math_operations

# Cara impor 2: Mengimpor konstanta dan fungsi tertentu secara langsung
from math_operations import (
    PI,
    celsius_ke_fahrenheit,
    celsius_ke_kelvin,
    keliling_lingkaran,
    luas_lingkaran,
)


def main() -> None:
    """Menjalankan pengujian seluruh fungsi pada modul math_operations."""
    print("=== PENGUJIAN MODUL MATH_OPERATIONS ===")
    print(f"Konstanta PI yang digunakan: {PI}\n")

    # 1. Pengujian Persegi (menggunakan import math_operations)
    sisi_uji = [4, 7.5]
    print("--- 1. Geometri: Persegi ---")
    for s in sisi_uji:
        luas = math_operations.luas_persegi(s)
        keliling = math_operations.keliling_persegi(s)
        print(f"Sisi = {s:<4} -> Luas = {luas:>6.2f} | Keliling = {keliling:>6.2f}")

    # 2. Pengujian Persegi Panjang (menggunakan import math_operations)
    dimensi_uji = [(5, 3), (10.5, 4)]
    print("\n--- 2. Geometri: Persegi Panjang ---")
    for p, l in dimensi_uji:
        luas = math_operations.luas_persegi_panjang(p, l)
        keliling = math_operations.keliling_persegi_panjang(p, l)
        print(
            f"Panjang = {p:<4}, Lebar = {l:<4} -> "
            f"Luas = {luas:>6.2f} | Keliling = {keliling:>6.2f}"
        )

    # 3. Pengujian Lingkaran (menggunakan from math_operations import ...)
    jari_uji = [7, 10]
    print("\n--- 3. Geometri: Lingkaran ---")
    for r in jari_uji:
        luas = luas_lingkaran(r)
        keliling = keliling_lingkaran(r)
        print(
            f"Jari-jari = {r:<4} -> "
            f"Luas = {luas:>6.2f} | Keliling = {keliling:>6.2f}"
        )

    # 4. Pengujian Konversi Suhu (menggunakan from math_operations import ...)
    suhu_uji = [0, 25, 37, 100]
    print("\n--- 4. Konversi Temperatur Suhu ---")
    for c in suhu_uji:
        fahrenheit = celsius_ke_fahrenheit(c)
        kelvin = celsius_ke_kelvin(c)
        print(
            f"{c:>5.1f} °C = {fahrenheit:>6.2f} °F | {kelvin:>6.2f} K"
        )


if __name__ == "__main__":
    main()