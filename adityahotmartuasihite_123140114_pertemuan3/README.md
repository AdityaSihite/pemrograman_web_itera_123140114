# PustakaKu — Aplikasi Manajemen Buku Pribadi (React + Vite)

## Identitas Mahasiswa
- **Nama Lengkap:** Aditya Hot Martua Sihite
- **NIM:** 123140114
- **Mata Kuliah:** Praktikum Pengembangan Aplikasi Web — Pertemuan 3 (React Basics)

## Deskripsi Aplikasi
**PustakaKu** adalah aplikasi manajemen buku pribadi berbasis React yang memungkinkan pengguna mencatat, mengelola, menyaring, dan memantau statistik buku berdasarkan statusnya (**Dimiliki**, **Sedang Dibaca**, dan **Ingin Dibeli**). Seluruh data buku tersimpan otomatis secara lokal menggunakan `localStorage`.

## Instruksi Instalasi dan Cara Menjalankan Aplikasi
1. Masuk ke direktori proyek:
   ```bash
   cd adityahotmartuasihite_123140114_pertemuan3
   ```
2. Pasang seluruh dependensi proyek:
   ```bash
   npm install
   ```
3. Jalankan server pengembangan:
   ```bash
   npm run dev
   ```
   Buka alamat URL yang muncul di terminal (`http://localhost:5173`).
4. Menjalankan Unit Test (Vitest + React Testing Library):
   ```bash
   npx vitest run
   ```

## Tangkapan Layar (Screenshot)
1. **Halaman Utama (Form Tambah/Edit Buku, Filter & Daftar Koleksi)**
   ![Halaman Utama](screenshot-home.png)

2. **Halaman Statistik Koleksi Buku**
   ![Halaman Statistik](screenshot-stats.png)

3. **Hasil Eksekusi Unit Test di Terminal**
   ![Laporan Unit Test](screenshot-test.png)

## Penjelasan Fitur React yang Digunakan
- **Functional Components & Hooks (`useState`, `useEffect`, `useMemo`):** Mengelola state form input, validasi error, serta sinkronisasi mode edit pada komponen `BookForm`.
- **Custom Hooks (`useLocalStorage` & `useBookStats`):** `useLocalStorage` membungkus logika penyimpanan data persisten ke `localStorage`, sedangkan `useBookStats` menghitung total dan persentase koleksi buku per kategori status.
- **Global State dengan Context API (`BookContext`):** Membagikan state daftar buku, filter status, pencarian, serta fungsi CRUD (`addBook`, `updateBook`, `deleteBook`) ke seluruh halaman dan komponen tanpa *prop drilling*.
- **Multi-Page Navigation (`react-router-dom`):** Mengatur perpindahan halaman antara `/` (`Home`) dan `/stats` (`Stats`) menggunakan `BrowserRouter`, `Routes`, `Route`, dan `NavLink`.
- **Type Checking (`PropTypes`):** Diterapkan pada seluruh komponen (`BookForm`, `BookFilter`, `BookList`, `Home`, `Stats`, dan `BookProvider`) untuk memvalidasi tipe data props.
- **Unit Testing (`Vitest` & `@testing-library/react`):** Menguji render awal, validasi form kosong, tambah buku + simpan `localStorage`, edit buku, hapus buku, serta filter dan navigasi halaman.