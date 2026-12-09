# RESTful API Mahasiswa & Matakuliah (Pyramid + SQLAlchemy + Alembic + PostgreSQL)

Aplikasi backend RESTful API menggunakan **Pyramid**, **SQLAlchemy**, **Alembic**, **Waitress**, dan **PostgreSQL 17** untuk mengelola data **Mahasiswa** dan **Matakuliah**.

## Identitas
* **Nama:** Aditya Hot Martua Sihite
* **NIM:** 123140114
* **Mata Kuliah:** Pengembangan Aplikasi Web (PAW) — Pertemuan 6

## Tech Stack & Konfigurasi Database
* **Framework & Server:** Pyramid, Waitress
* **ORM & Migrasi:** SQLAlchemy, Alembic
* **Database:** PostgreSQL 17 (`pyramid_mahasiswa`, user `postgres`, password `postgres`)
* **Koneksi (`development.ini` & `production.ini`):** `postgresql+psycopg2://postgres:postgres@localhost:5432/pyramid_mahasiswa`

## Cara Menjalankan Proyek
1. Buat dan aktifkan virtual environment (`python -m venv venv` lalu `.\venv\Scripts\Activate.ps1`).
2. Install dependensi proyek: `pip install -e .`
3. Jalankan migrasi database: `alembic -c development.ini upgrade head`
4. Isi data awal (seeding): `initialize_pyramid_mahasiswa_db development.ini`
5. Jalankan server: `pserve development.ini --reload` (aktif di `http://127.0.0.1:6543`).

## Daftar Endpoint API

### Mahasiswa
* `GET /api/mahasiswa` — Mengambil seluruh data mahasiswa.
* `GET /api/mahasiswa/{id}` — Mengambil detail mahasiswa berdasarkan `id`.
* `POST /api/mahasiswa` — Menambah data mahasiswa (`nim`, `nama`, `jurusan`).
* `PUT /api/mahasiswa/{id}` — Memperbarui data mahasiswa berdasarkan `id`.
* `DELETE /api/mahasiswa/{id}` — Menghapus data mahasiswa berdasarkan `id`.

### Matakuliah
* `GET /api/matakuliah` — Mengambil seluruh data mata kuliah.
* `GET /api/matakuliah/{id}` — Mengambil detail mata kuliah berdasarkan `id`.
* `POST /api/matakuliah` — Menambah data mata kuliah (`kode_mk`, `nama_mk`, `sks`, `semester`).
* `PUT /api/matakuliah/{id}` — Memperbarui data mata kuliah berdasarkan `id`.
* `DELETE /api/matakuliah/{id}` — Menghapus data mata kuliah berdasarkan `id`.

## Dokumentasi Hasil Pengujian

### 1. GET & POST Matakuliah
![GET dan POST Matakuliah](screenshots/01_matakuliah_get_post.png)

### 2. PUT & DELETE Matakuliah
![PUT dan DELETE Matakuliah](screenshots/02_matakuliah_put_delete.png)

### 3. Validasi Error Handling (404 Not Found & 400 Bad Request)
![Validasi Error 404 dan 400](screenshots/03_validasi_error_404_400.png)