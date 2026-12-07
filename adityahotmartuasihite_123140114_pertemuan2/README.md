# ITERA Student Productivity Hub — Personal Dashboard (ES6+)

## Identitas Mahasiswa
- **Nama Lengkap:** Aditya Hot Martua Sihite
- **NIM:** 123140114
- **Mata Kuliah:** Praktikum Pengembangan Aplikasi Web — Pertemuan 2 (JavaScript Next Gen ES6+)

## Penjelasan Singkat Aplikasi & Fitur
Aplikasi **ITERA Student Productivity Hub** adalah *Personal Dashboard* berbasis web yang dirancang untuk membantu produktivitas mahasiswa Institut Teknologi Sumatera (ITERA) dalam mengelola agenda kuliah, praktikum, dan kegiatan organisasi.

### Fitur Utama:
1. **Manajemen Agenda & Tugas (CRUD + Filter):** Pengguna dapat menambah agenda baru, mengedit detail agenda yang sudah tersimpan, menandai agenda selesai/belum selesai, menghapus agenda, serta menyaring daftar berdasarkan status dan kategori (`Kuliah`, `Praktikum`, `Organisasi`, `Pribadi`).
2. **Penyimpanan Persisten (`localStorage`):** Seluruh daftar agenda otomatis disimpan di `localStorage` sehingga data tetap aman saat halaman dimuat ulang.
3. **Widget Cuaca Real-time Kampus ITERA (Open-Meteo API):** Mengambil suhu, kecepatan angin, dan kondisi cuaca terkini di koordinat kampus ITERA (Lampung Selatan) secara asinkron.
4. **Widget Inspirasi Harian (DummyJSON Quotes API) & Impor Contoh Tugas (JSONPlaceholder API):** Menyediakan kutipan motivasi acak dan tombol impor contoh tugas dari REST API publik.
5. **Jam & Tanggal Real-time:** Menampilkan waktu dan hari aktif secara langsung di bagian header dashboard.

## Tangkapan Layar (Screenshot)
1. **Tampilan Dashboard Utama (Widget Cuaca, Kutipan, dan Daftar Agenda)**
   ![Dashboard Utama](screenshot-dashboard-1.png)

2. **Tampilan Mode Edit Agenda & Filter Kategori**
   ![Mode Edit dan Filter](screenshot-dashboard-2.png)

## Daftar Fitur ES6+ yang Diimplementasikan (`script.js`)

| Fitur ES6+ | Lokasi Baris Kode (`script.js`) | Keterangan Implementasi |
| :--- | :--- | :--- |
| **`const` dan `let`** | Baris `5–8`, `120–121`, `140–152`, `328–330`, `381` | `const` digunakan untuk konstanta endpoint API, kunci `localStorage`, dan variabel tetap; `let` digunakan untuk instance global `app`. |
| **Classes (`class`)** | Baris `11–46` (`TaskItem`) & Baris `49–378` (`DashboardApp`) | Pemodelan entitas tugas pada `TaskItem` dan pengelolaan state, storage, fetch API, serta DOM rendering pada `DashboardApp`. |
| **Arrow Functions (`=>`)** | Baris `90`, `95`, `97`, `102`, `107–109`, `120`, `148`, `215`, `267`, `282`, `290`, `298`, `316`, `329`, `352`, `382` | Digunakan pada event listener, fungsi pembaruan jam, serta array methods (`.map()`, `.filter()`, `.find()`). |
| **Template Literals (`` `...` ``)** | Baris `160`, `163`, `167–175`, `177`, `191`, `194`, `197–200`, `202`, `230`, `342–346`, `352–374` | Digunakan untuk interpolasi string error HTTP dan rendering dinamis HTML kartu cuaca, kutipan, serta daftar tugas. |
| **Async / Await & Promises** | Baris `112–117` (`Promise.all`), `159–179` (`fetchWeather`), `190–204` (`fetchQuote`), `206–235` (`fetchSampleTodos`) | Pengambilan data API publik secara paralel dan berurutan dengan penanganan error `try / catch / finally`. |
| **Destructuring & Spread Operator (`...`)** | Parameter destructuring: Baris `12–20`, `37`, `164`, `195`, `215`, `259`, `352`<br>Spread operator: Baris `32`, `39`, `226`, `261` | Ekstraksi properti objek parameter & respons JSON serta pembaruan array/objek state secara *immutable*. |