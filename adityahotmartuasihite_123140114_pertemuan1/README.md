# Aplikasi Kasir & Keranjang Belanja Sederhana (Mini POS)

## Identitas Mahasiswa
- **Nama Lengkap:** Aditya Hot Martua Sihite
- **NIM:** 123140114
- **Kelas Praktikum:** RB
- **Mata Kuliah:** Praktikum Pengembangan Aplikasi Web — Pertemuan 1 (JavaScript Dasar)

## Deskripsi Aplikasi
Aplikasi **Mini POS (Point of Sale)** ini merupakan aplikasi web kasir dan keranjang belanja sederhana untuk studi kasus **kasir kantin atau toko kampus**. Aplikasi dirancang untuk membantu proses pencatatan transaksi penjualan secara cepat, memvalidasi input barang, menghitung subtotal, total belanja, potongan diskon, serta uang kembalian secara otomatis, dan mempertahankan data transaksi menggunakan `localStorage`.

## Panduan Menjalankan Aplikasi
1. Unduh atau clone repository ini ke komputer lokal.
2. Buka folder proyek `[NAMA]_[NIM]_pertemuan1` menggunakan **Visual Studio Code**.
3. Pastikan ekstensi **Live Server** sudah terpasang di VS Code.
4. Klik kanan pada file `index.html`, lalu pilih **Open with Live Server** (atau buka langsung `index.html` melalui browser modern seperti Chrome/Edge).

## Daftar Fitur
- [x] **Validasi Form Input Barang:** Memvalidasi nama barang (minimal 3 karakter), harga satuan (angka positif minimal Rp 500), dan jumlah/qty (angka bulat minimal 1) disertai pesan peringatan merah di bawah input yang salah.
- [x] **Kalkulator Subtotal & Total Belanja:** Menghitung `Subtotal = Harga Satuan × Qty` per baris serta menjumlahkan total belanja secara otomatis.
- [x] **Kalkulator Diskon Sederhana:** Memberikan potongan diskon 10% otomatis jika total belanja mencapai minimal Rp 50.000 atau melalui kode promo `HEMAT10`.
- [x] **Kalkulator Pembayaran & Kembalian:** Menghitung selisih `Uang Bayar - Total Akhir` secara real-time serta memberi peringatan jika uang bayar belum mencukupi.
- [x] **Manajemen Keranjang & LocalStorage:** Menampilkan daftar belanja dalam tabel interaktif, mendukung penghapusan per item, penyimpanan persisten dengan `JSON.stringify()` / `JSON.parse()`, serta tombol **Transaksi Baru / Reset**.

## Tangkapan Layar (Screenshot)
*(Ganti bagian ini dengan minimal 3 tangkapan layar aplikasi Anda)*

1. **Tampilan Form Input Utama & Keranjang Kosong**
   ![Tampilan Utama](screenshot-1.png)

2. **Tampilan Validasi Error pada Form Input**
   ![Validasi Error](screenshot-2.png)

3. **Tampilan Hasil Perhitungan Kalkulator, Diskon, dan Tabel Belanja**
   ![Hasil Perhitungan](screenshot-3.png)

## Penjelasan Teknis Singkat
1. **Penanganan Validasi Input (`validasiInputBarang`):**
   Sebelum barang ditambahkan ke array `keranjang`, fungsi memeriksa panjang karakter nama (`trim().length >= 3`), batas minimum harga (`>= 500`), dan bilangan bulat kuantitas (`Number.isInteger(qty) && qty >= 1`). Jika salah satu gagal, proses penambahan dibatalkan dan pesan error ditampilkan di bawah input terkait.
2. **Algoritma Kalkulator Keuangan (`hitungRingkasanBelanja` & `hitungKembalian`):**
   Total belanja dihitung menggunakan metode `Array.prototype.reduce()` atas perkalian `harga * qty` setiap item. Jika total memenuhi syarat (`>= 50000` atau kode `HEMAT10`), sistem menghitung diskon 10% (`Math.round(totalBelanja * 0.10)`) untuk memperoleh `totalAkhir`, lalu mengurangkannya dari input `uangBayar` secara real-time.
3. **Mekanisme Serialisasi `localStorage`:**
   Setiap kali item ditambahkan atau dihapus, array objek `keranjang` diserialisasi menjadi string JSON menggunakan `JSON.stringify(keranjang)` dan disimpan ke `localStorage`. Saat halaman dimuat ulang (`DOMContentLoaded`), data dibaca kembali dengan `JSON.parse()` sehingga daftar belanja tetap bertahan meskipun halaman di-refresh.