# Praktikum Pengembangan Aplikasi Web — Pertemuan 4 (Python Dasar)

## Identitas Mahasiswa
* **Nama:** Aditya Hot Martua Sihite
* **NIM:** 123140114
* **Program Studi:** Teknik Informatika — Institut Teknologi Sumatera (ITERA)

---

## Struktur Direktori Proyek

```text
adityahotmartuasihite_123140114_pertemuan4/
├── screenshots/
│   ├── soal1_bmi.png
│   ├── soal2_nilai.png
│   └── soal3_math.png
├── .gitignore
├── README.md
├── tugas1_bmi.py
├── tugas2_nilai_mahasiswa.py
├── math_operations.py
└── main.py
```

---

## Deskripsi Alur Kerja & Fungsi Program

### 1. Soal 1 — Program Penghitung BMI Sederhana (`tugas1_bmi.py`)
* **Alur Kerja:**
  1. Program menerima input berat badan (dalam `kg`) dan tinggi badan (dalam `m`) melalui terminal.
  2. Melakukan validasi agar nilai berat dan tinggi badan bernilai lebih besar dari `0`.
  3. Menghitung skor Body Mass Index menggunakan rumus `BMI = berat / (tinggi * tinggi)`.
  4. Menentukan kategori berat badan menggunakan percabangan `if-elif-else` (`< 18.5`, `18.5–24.9`, `25–29.9`, dan `>= 30`).
  5. Menampilkan nilai BMI dalam format 2 angka desimal beserta kategori status berat badannya ke konsol.
* **Fungsi pada `tugas1_bmi.py`:**
  * `hitung_bmi(berat: float, tinggi: float) -> float`: Menghitung dan mengembalikan nilai BMI berdasarkan input berat dan tinggi badan.
  * `tentukan_kategori_bmi(bmi: float) -> str`: Mengevaluasi nilai BMI dan mengembalikan label kategori (`Berat badan kurang`, `Berat badan normal`, `Berat badan berlebih`, atau `Obesitas`).
  * `main() -> None`: Mengatur alur input pengguna, pemanggilan fungsi kalkulasi, dan pencetakan hasil ke terminal.

---

### 2. Soal 2 — Program Pengelolaan Data Nilai Mahasiswa (`tugas2_nilai_mahasiswa.py`)
* **Alur Kerja:**
  1. Menyimpan 5 data mahasiswa dalam struktur `list` berisi `dictionary` dengan kunci `nama`, `nim`, `nilai_uts`, `nilai_uas`, dan `nilai_tugas`.
  2. Menghitung nilai akhir masing-masing mahasiswa berdasarkan bobot `(30% * UTS) + (40% * UAS) + (30% * Tugas)`.
  3. Menentukan predikat huruf (`A`, `B`, `C`, `D`, atau `E`) sesuai rentang nilai akhir.
  4. Mencetak seluruh data mahasiswa ke dalam tabel berkolom sejajar di terminal.
  5. Mencari dan menampilkan informasi mahasiswa dengan nilai akhir tertinggi dan nilai akhir terendah.
* **Fungsi pada `tugas2_nilai_mahasiswa.py`:**
  * `hitung_nilai_akhir(uts: float, uas: float, tugas: float) -> float`: Menghitung nilai akhir berbobot dari komponen UTS, UAS, dan Tugas.
  * `tentukan_grade(nilai_akhir: float) -> str`: Mengonversi skor nilai akhir menjadi huruf mutu (`A` untuk `>= 80`, `B` untuk `70–79`, `C` untuk `60–69`, `D` untuk `50–59`, dan `E` untuk `< 50`).
  * `tampilkan_tabel_mahasiswa(daftar_mahasiswa: list[dict]) -> None`: Menampilkan seluruh rekap data mahasiswa dalam format tabel rapi di terminal.
  * `cari_nilai_ekstrem(daftar_mahasiswa: list[dict]) -> tuple[dict, dict]`: Mengembalikan pasangan dictionary mahasiswa dengan nilai tertinggi dan terendah.
  * `main() -> None`: Menjalankan pemrosesan data nilai, pencetakan tabel, dan ringkasan nilai ekstrem.

---

### 3. Soal 3 — Modul Matematika & Program Pengujian (`math_operations.py` & `main.py`)
* **Alur Kerja:**
  1. `math_operations.py` berfungsi sebagai modul kustom yang memuat konstanta `PI = 3.14159`, fungsi perhitungan luas dan keliling untuk 3 bangun datar (persegi, persegi panjang, lingkaran), serta 2 fungsi konversi temperatur suhu (Celsius ke Fahrenheit dan Celsius ke Kelvin).
  2. `main.py` mengimpor modul `math_operations` menggunakan dua metode berbeda, yaitu `import math_operations` dan `from math_operations import ...`.
  3. Seluruh fungsi di dalam modul dipanggil dengan berbagai nilai uji dan hasil perhitungannya dicetak secara terstruktur di terminal.
* **Konstanta & Fungsi pada `math_operations.py`:**
  * `PI = 3.14159`: Konstanta nilai pendekatan $\pi$.
  * `luas_persegi(sisi: float) -> float` & `keliling_persegi(sisi: float) -> float`: Menghitung luas dan keliling bangun datar persegi.
  * `luas_persegi_panjang(panjang: float, lebar: float) -> float` & `keliling_persegi_panjang(panjang: float, lebar: float) -> float`: Menghitung luas dan keliling bangun datar persegi panjang.
  * `luas_lingkaran(jari_jari: float) -> float` & `keliling_lingkaran(jari_jari: float) -> float`: Menghitung luas dan keliling bangun datar lingkaran menggunakan `PI`.
  * `celsius_ke_fahrenheit(celsius: float) -> float`: Mengonversi suhu dari Celsius ke Fahrenheit dengan rumus `(C * 9/5) + 32`.
  * `celsius_ke_kelvin(celsius: float) -> float`: Mengonversi suhu dari Celsius ke Kelvin dengan rumus `C + 273.15`.

---

## Cara Menjalankan Program di Terminal

1. Buka terminal dan arahkan direktori kerja ke folder proyek:
   ```bash
   cd adityahotmartuasihite_123140114_pertemuan4
   ```
2. Jalankan masing-masing berkas skrip Python dengan perintah berikut:
   * **Menjalankan Soal 1 (Program Penghitung BMI):**
     ```bash
     python tugas1_bmi.py
     ```
   * **Menjalankan Soal 2 (Program Pengelolaan Nilai Mahasiswa):**
     ```bash
     python tugas2_nilai_mahasiswa.py
     ```
   * **Menjalankan Soal 3 (Program Pengujian Modul Matematika):**
     ```bash
     python main.py
     ```
   *(Catatan: Gunakan perintah `py` sebagai pengganti `python` jika menjalankan skrip melalui Python Launcher di Windows.)*

---

## Bukti Hasil Eksekusi Terminal

### 1. Hasil Eksekusi Soal 1 (`tugas1_bmi.py`)
![Hasil Eksekusi Soal 1](./screenshots/soal1_bmi.png)

### 2. Hasil Eksekusi Soal 2 (`tugas2_nilai_mahasiswa.py`)
![Hasil Eksekusi Soal 2](./screenshots/soal2_nilai.png)

### 3. Hasil Eksekusi Soal 3 (`main.py`)
![Hasil Eksekusi Soal 3](./screenshots/soal3_math.png)