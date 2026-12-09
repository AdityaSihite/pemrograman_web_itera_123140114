"""Program Penghitung BMI (Body Mass Index) Sederhana."""


def hitung_bmi(berat: float, tinggi: float) -> float:
    """Menghitung nilai Body Mass Index (BMI).

    Args:
        berat (float): Berat badan dalam satuan kilogram (kg).
        tinggi (float): Tinggi badan dalam satuan meter (m).

    Returns:
        float: Nilai hasil perhitungan BMI.
    """
    return berat / (tinggi * tinggi)


def tentukan_kategori_bmi(bmi: float) -> str:
    """Menentukan kategori status berat badan berdasarkan nilai BMI.

    Args:
        bmi (float): Nilai BMI yang telah dihitung.

    Returns:
        str: Kategori status berat badan sesuai standar WHO/modul.
    """
    if bmi < 18.5:
        return "Berat badan kurang"
    elif 18.5 <= bmi < 25:
        return "Berat badan normal"
    elif 25 <= bmi < 30:
        return "Berat badan berlebih"
    else:
        return "Obesitas"


def main() -> None:
    """Fungsi utama untuk menjalankan interaksi input dan output BMI."""
    print("=== PROGRAM PENGHITUNG BMI SEDERHANA ===")
    berat = float(input("Masukkan berat badan (kg) : "))
    tinggi = float(input("Masukkan tinggi badan (m) : "))

    if tinggi <= 0 or berat <= 0:
        print("Error: Berat dan tinggi badan harus lebih besar dari 0.")
        return

    nilai_bmi = hitung_bmi(berat, tinggi)
    kategori = tentukan_kategori_bmi(nilai_bmi)

    print("\n--- Hasil Perhitungan ---")
    print(f"Nilai BMI : {nilai_bmi:.2f}")
    print(f"Kategori  : {kategori}")


if __name__ == "__main__":
    main()