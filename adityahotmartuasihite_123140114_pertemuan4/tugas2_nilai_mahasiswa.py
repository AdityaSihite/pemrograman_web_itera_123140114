"""Program Pengelolaan Data Nilai Mahasiswa."""


def hitung_nilai_akhir(uts: float, uas: float, tugas: float) -> float:
    """Menghitung nilai akhir mahasiswa berdasarkan bobot komponen.

    Args:
        uts (float): Nilai Ujian Tengah Semester (bobot 30%).
        uas (float): Nilai Ujian Akhir Semester (bobot 40%).
        tugas (float): Nilai Tugas (bobot 30%).

    Returns:
        float: Nilai akhir gabungan.
    """
    return (0.30 * uts) + (0.40 * uas) + (0.30 * tugas)


def tentukan_grade(nilai_akhir: float) -> str:
    """Menentukan grade huruf berdasarkan nilai akhir mahasiswa.

    Args:
        nilai_akhir (float): Nilai akhir mahasiswa (skala 0-100).

    Returns:
        str: Huruf mutu ('A', 'B', 'C', 'D', atau 'E').
    """
    if nilai_akhir >= 80:
        return "A"
    elif 70 <= nilai_akhir < 80:
        return "B"
    elif 60 <= nilai_akhir < 70:
        return "C"
    elif 50 <= nilai_akhir < 60:
        return "D"
    else:
        return "E"


def tampilkan_tabel_mahasiswa(daftar_mahasiswa: list[dict]) -> None:
    """Menampilkan seluruh data nilai mahasiswa dalam format tabel rapi.

    Args:
        daftar_mahasiswa (list[dict]): Daftar dictionary data mahasiswa
            yang sudah dilengkapi nilai_akhir dan grade.

    Returns:
        None
    """
    garis = "=" * 72
    print(garis)
    print(
        f"{'No':<4} | {'Nama Mahasiswa':<28} | {'NIM':<11} | "
        f"{'Nilai Akhir':>11} | {'Grade':^5}"
    )
    print(garis)

    for indeks, mhs in enumerate(daftar_mahasiswa, start=1):
        print(
            f"{indeks:<4} | {mhs['nama']:<28} | {mhs['nim']:<11} | "
            f"{mhs['nilai_akhir']:>11.2f} | {mhs['grade']:^5}"
        )
    print(garis)


def cari_nilai_ekstrem(daftar_mahasiswa: list[dict]) -> tuple[dict, dict]:
    """Mencari mahasiswa dengan nilai akhir tertinggi dan terendah.

    Args:
        daftar_mahasiswa (list[dict]): Daftar dictionary data mahasiswa.

    Returns:
        tuple[dict, dict]: Pasangan dictionary (tertinggi, terendah).
    """
    tertinggi = max(daftar_mahasiswa, key=lambda mhs: mhs["nilai_akhir"])
    terendah = min(daftar_mahasiswa, key=lambda mhs: mhs["nilai_akhir"])
    return tertinggi, terendah


def main() -> None:
    """Fungsi utama untuk memproses dan menampilkan data nilai mahasiswa."""
    data_mahasiswa = [
        {
            "nama": "Aditya Hot Martua Sihite",
            "nim": "123140114",
            "nilai_uts": 85,
            "nilai_uas": 88,
            "nilai_tugas": 90,
        },
        {
            "nama": "Rizky Pratama",
            "nim": "123140021",
            "nilai_uts": 74,
            "nilai_uas": 76,
            "nilai_tugas": 78,
        },
        {
            "nama": "Siti Nurhaliza",
            "nim": "123140045",
            "nilai_uts": 62,
            "nilai_uas": 65,
            "nilai_tugas": 68,
        },
        {
            "nama": "Budi Santoso",
            "nim": "123140078",
            "nilai_uts": 52,
            "nilai_uas": 55,
            "nilai_tugas": 58,
        },
        {
            "nama": "Dina Marlina",
            "nim": "123140099",
            "nilai_uts": 40,
            "nilai_uas": 45,
            "nilai_tugas": 48,
        },
    ]

    for mhs in data_mahasiswa:
        nilai_akhir = hitung_nilai_akhir(
            mhs["nilai_uts"],
            mhs["nilai_uas"],
            mhs["nilai_tugas"],
        )
        mhs["nilai_akhir"] = nilai_akhir
        mhs["grade"] = tentukan_grade(nilai_akhir)

    print("=== DAFTAR NILAI AKHIR MAHASISWA ===")
    tampilkan_tabel_mahasiswa(data_mahasiswa)

    tertinggi, terendah = cari_nilai_ekstrem(data_mahasiswa)
    print("\n--- Ringkasan Nilai Ekstrem ---")
    print(
        f"Nilai Tertinggi : {tertinggi['nama']} ({tertinggi['nim']}) - "
        f"{tertinggi['nilai_akhir']:.2f} (Grade {tertinggi['grade']})"
    )
    print(
        f"Nilai Terendah  : {terendah['nama']} ({terendah['nim']}) - "
        f"{terendah['nilai_akhir']:.2f} (Grade {terendah['grade']})"
    )


if __name__ == "__main__":
    main()