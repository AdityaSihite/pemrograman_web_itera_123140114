"""Program utama untuk mendemonstrasikan Sistem Manajemen Perpustakaan OOP."""

from library import Library
from library_item import Book, Magazine


def main() -> None:
    """Menjalankan simulasi lengkap fitur sistem manajemen perpustakaan."""
    perpustakaan = Library("Perpustakaan Teknik Informatika ITERA")

    # 1. Menambahkan beberapa objek Book dan Magazine ke perpustakaan
    print("=== 1. PENAMBAHAN KOLEKSI PERPUSTAKAAN ===")
    koleksi_awal = [
        Book(
            item_id="BK-001",
            judul="Clean Code: A Handbook of Agile Software Craftsmanship",
            tahun_terbit=2008,
            penulis="Robert C. Martin",
            jumlah_halaman=464,
        ),
        Book(
            item_id="BK-002",
            judul="Python Crash Course",
            tahun_terbit=2023,
            penulis="Eric Matthes",
            jumlah_halaman=552,
        ),
        Book(
            item_id="BK-003",
            judul="Fluent Python",
            tahun_terbit=2022,
            penulis="Luciano Ramalho",
            jumlah_halaman=1012,
        ),
        Magazine(
            item_id="MJ-001",
            judul="National Geographic Indonesia",
            tahun_terbit=2026,
            edisi="Edisi Oktober 2026",
            penerbit="Kompas Gramedia",
        ),
        Magazine(
            item_id="MJ-002",
            judul="IEEE Spectrum",
            tahun_terbit=2026,
            edisi="Vol. 63 No. 11",
            penerbit="IEEE",
        ),
    ]

    for item in koleksi_awal:
        perpustakaan.tambah_item(item)

    # 2. Menampilkan seluruh daftar item yang tersedia
    perpustakaan.tampilkan_item_tersedia()

    # 3. Demonstrasi Polymorphism (method yang sama, perilaku berbeda tiap subclass)
    print("\n=== 2. DEMONSTRASI POLYMORPHISM (SIMULASI DENDA 3 HARI) ===")
    hari_telat = 3
    for item in [koleksi_awal[0], koleksi_awal[3]]:
        denda = item.hitung_denda(hari_telat)
        print(
            f"- {item.judul} ({item.__class__.__name__}) -> "
            f"Denda {hari_telat} hari: Rp{denda:,}"
        )

    # 4. Demonstrasi Encapsulation & Property Decorator (Peminjaman & Ketersediaan)
    print("\n=== 3. DEMONSTRASI PEMINJAMAN & STATUS KETERSEDIAAN ===")
    perpustakaan.pinjam_item("BK-002")
    perpustakaan.pinjam_item("MJ-001")

    # Menampilkan ulang katalog tersedia setelah 2 item dipinjam
    perpustakaan.tampilkan_item_tersedia()

    # Mengembalikan 1 item
    print()
    perpustakaan.kembalikan_item("BK-002")

    # 5. Demonstrasi Pencarian berdasarkan Judul dan ID
    perpustakaan.cari_item("Python")
    perpustakaan.cari_item("MJ-001")


if __name__ == "__main__":
    main()