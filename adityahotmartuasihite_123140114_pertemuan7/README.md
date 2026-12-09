```markdown
# RESTful API Katalog Produk & Kategori (Pyramid + SQLAlchemy + Alembic + Marshmallow)

Aplikasi backend RESTful API untuk manajemen katalog produk dan kategori menggunakan **Pyramid**, **Waitress**, **SQLAlchemy**, **Alembic**, **Marshmallow**, dan **PostgreSQL**, dengan pemisahan logika bisnis melalui **Service Layer** serta pengujian otomatis menggunakan **pytest**.

## Identitas Praktikan
- **Nama:** Aditya Hot Martua Sihite
- **NIM:** 123140114
- **Mata Kuliah:** Pengembangan Aplikasi Web (PAW) — Pertemuan 7

## Relasi Model Data
- **`Category` (`categories`)** — Menyimpan `id`, `name` (unik), dan `description`.
- **`Product` (`products`)** — Menyimpan `id`, `category_id` (foreign key ke `categories.id` dengan `ON DELETE CASCADE`), `sku` (unik), `name`, `price`, dan `stock`.
- **Relasi:** One-to-Many (`Category.products` <-> `Product.category`), di mana satu kategori dapat memiliki banyak produk.

## Instalasi & Konfigurasi Database
1. Pastikan layanan PostgreSQL aktif dan buat database `katalog_pertemuan7` (default lokal: `postgres:postgres` di `localhost:5432`).
2. Pastikan `sqlalchemy.url` pada `development.ini` dan `alembic.ini` mengarah ke database `katalog_pertemuan7`.
3. Buat dan aktifkan virtual environment, lalu pasang paket beserta dependensi pengujian:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -e ".[testing]"
   ```

## Migrasi Alembic, Seeding, Menjalankan Server, & Unit Test
1. Terapkan migrasi skema tabel ke PostgreSQL:
   ```powershell
   alembic upgrade head
   ```
2. Isi data awal (seeding) kategori dan produk:
   ```powershell
   seed_katalog_db development.ini
   ```
3. Jalankan server REST API (`pserve`):
   ```powershell
   pserve development.ini --reload
   ```
   Server berjalan di `http://127.0.0.1:6543`.
4. Jalankan unit test (`pytest`):
   ```powershell
   pytest -v
   ```

## Daftar Endpoint API
- `GET /api/categories` — Mengambil daftar seluruh kategori
- `POST /api/categories` — Menambahkan kategori baru
- `GET /api/categories/{id}` — Mengambil detail kategori berdasarkan `id`
- `PUT /api/categories/{id}` — Memperbarui data kategori berdasarkan `id`
- `DELETE /api/categories/{id}` — Menghapus kategori berdasarkan `id`
- `GET /api/products` — Mengambil daftar seluruh produk
- `POST /api/products` — Menambahkan produk baru
- `GET /api/products/{id}` — Mengambil detail produk berdasarkan `id`
- `PUT /api/products/{id}` — Memperbarui data produk berdasarkan `id`
- `DELETE /api/products/{id}` — Menghapus produk berdasarkan `id`
```