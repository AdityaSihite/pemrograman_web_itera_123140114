"""Program utama untuk mendemonstrasikan Sistem Manajemen Perpustakaan OOP."""

from library import Library
from library_item import Book, Magazine
from member import Member


def main() -> None:
    """Menjalankan simulasi lengkap fitur sistem manajemen perpustakaan."""
    perpustakaan = Library("Perpustakaan Teknik Informatika ITERA")

    # 1. Mendaftarkan anggota dan menambahkan koleksi Book serta Magazine
    print("=== 1. REGISTRASI ANGGOTA & PENAMBAHAN KOLEKSI ===")
    anggota1 = Member("MBR-001", "Aditya Hot Martua Sihite")
    anggota2 = Member("MBR-002", "Rizky Pratama")
    perpustakaan.daftar_member(anggota1)
    perpustakaan.daftar_member(anggota2)

    koleksi_awal = [
        Book("BK-001", "Clean Code", 2008, "Robert C. Martin", 464),
        Book("BK-002", "Python Crash Course", 2023, "Eric Matthes", 552),
        Book("BK-003", "Fluent Python", 2022, "Luciano Ramalho", 1012),
        Magazine("MJ-001", "National Geographic Indonesia", 2026, "Oktober 2026", "Kompas Gramedia"),
        Magazine("MJ-002", "IEEE Spectrum", 2026, "Vol. 63 No. 11", "IEEE"),
    ]
    for item in koleksi_awal:
        perpustakaan.tambah_item(item)

    # 2. Menampilkan daftar item yang tersedia
    perpustakaan.tampilkan_item_tersedia()

    # 3. Demonstrasi Polymorphism (perhitungan denda berbeda antar subclass)
    print("\n=== 2. DEMONSTRASI POLYMORPHISM (SIMULASI DENDA 3 HARI) ===")
    for item in [koleksi_awal[0], koleksi_awal[3]]:
        print(
            f"- {item.judul} ({item.__class__.__name__}) -> "
            f"Denda 3 hari: Rp{item.hitung_denda(3):,}"
        )

    # 4. Demonstrasi Peminjaman, Encapsulation & Property Decorator
    print("\n=== 3. DEMONSTRASI PEMINJAMAN & STATUS ANGGOTA ===")
    perpustakaan.pinjam_item("BK-002", "MBR-001")
    perpustakaan.pinjam_item("MJ-001", "MBR-002")
    print(f"Info Anggota: {anggota1.get_info_member()}")

    perpustakaan.tampilkan_item_tersedia()

    print()
    perpustakaan.kembalikan_item("BK-002", "MBR-001")

    # 5. Pencarian item berdasarkan judul dan ID
    perpustakaan.cari_item("Python")
    perpustakaan.cari_item("MJ-001")


if __name__ == "__main__":
    main()