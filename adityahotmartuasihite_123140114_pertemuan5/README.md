# Praktikum Pengembangan Aplikasi Web — Pertemuan 5 (Python OOP)

## Identitas Mahasiswa
* **Nama Lengkap:** Aditya Hot Martua Sihite
* **NIM:** 123140114
* **Kelas Praktikum:** RA

---

## Deskripsi Program & Implementasi 4 Pilar OOP

Program ini merupakan **Sistem Manajemen Perpustakaan Sederhana** berbasis konsol yang mengelola koleksi buku dan majalah menggunakan paradigma pemrograman berorientasi objek (*Object-Oriented Programming*) pada Python.

### Alur Kerja Program
1. Menginisialisasi objek `Library` sebagai wadah pengelolaan katalog perpustakaan.
2. Membuat objek turunan `Book` dan `Magazine`, lalu mendaftarkannya ke dalam perpustakaan melalui method `tambah_item()`.
3. Menampilkan daftar item yang berstatus tersedia menggunakan `tampilkan_item_tersedia()`.
4. Mendemonstrasikan perhitungan denda keterlambatan secara polimorfik antara objek buku dan majalah.
5. Mengubah status ketersediaan item melalui simulasi peminjaman (`pinjam_item()`) dan pengembalian (`kembalikan_item()`).
6. Mencari koleksi perpustakaan berdasarkan kecocokan ID maupun potongan judul menggunakan `cari_item()`.

### Penerapan 4 Pilar OOP
1. **Class & Object (`library_item.py`, `library.py`):**
   * Kelas `LibraryItem`, `Book`, `Magazine`, dan `Library` dirancang dengan tanggung jawab terpisah untuk memodelkan entitas item perpustakaan dan pengelolaannya.
2. **Inheritance (`library_item.py`):**
   * `LibraryItem(ABC)` didefinisikan sebagai *abstract base class* yang diwarisi oleh subclass `Book` dan `Magazine` menggunakan `super().__init__(...)`.
3. **Encapsulation (`library_item.py`, `library.py`):**
   * Menggunakan atribut *protected* (`_item_id`, `_judul`, `_tahun_terbit`, `_nama_perpustakaan`) dan *private* (`__is_dipinjam`, `__koleksi`) untuk mencegah modifikasi langsung dari luar kelas.
   * Menyediakan kontrol akses tervalidasi melalui `@property` dan `@is_dipinjam.setter`.
4. **Polymorphism (`library_item.py`):**
   * Method abstrak `get_detail()` dan `hitung_denda(hari_terlambat)` di-*override* oleh `Book` (denda Rp2.000/hari) dan `Magazine` (denda Rp1.000/hari) sehingga dapat dipanggil secara seragam pada koleksi campuran.

---

## Panduan Menjalankan Program

1. Buka terminal dan masuk ke direktori proyek:
   ```bash
   cd adityahotmartuasihite_123140114_pertemuan5
   ```
2. Jalankan skrip utama program:
   ```bash
   python main.py
   ```
   *(Gunakan `py main.py` apabila menjalankan melalui Python Launcher di Windows.)*

---

## Bukti Hasil Eksekusi Terminal

![Hasil Eksekusi Sistem Manajemen Perpustakaan](./screenshots/output_program.png)