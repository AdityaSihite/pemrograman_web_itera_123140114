"""Modul pengelolaan koleksi perpustakaan melalui class Library."""

from library_item import LibraryItem


class Library:
    """Class pengelola koleksi item di dalam perpustakaan."""

    def __init__(self, nama_perpustakaan: str) -> None:
        """Menginisialisasi objek perpustakaan dengan koleksi kosong.

        Args:
            nama_perpustakaan (str): Nama unit perpustakaan.
        """
        self._nama_perpustakaan = nama_perpustakaan
        self.__koleksi: list[LibraryItem] = []

    @property
    def nama_perpustakaan(self) -> str:
        """Mengembalikan nama perpustakaan."""
        return self._nama_perpustakaan

    @property
    def total_item(self) -> int:
        """Mengembalikan jumlah total seluruh item yang terdaftar."""
        return len(self.__koleksi)

    def tambah_item(self, item: LibraryItem) -> bool:
        """Menambahkan item baru ke dalam koleksi private __koleksi.

        Args:
            item (LibraryItem): Objek turunan LibraryItem (Book atau Magazine).

        Returns:
            bool: True jika berhasil ditambahkan, False jika ID duplikat.

        Raises:
            TypeError: Jika objek bukan turunan dari LibraryItem.
        """
        if not isinstance(item, LibraryItem):
            raise TypeError("Item harus merupakan turunan dari class LibraryItem.")

        for existing in self.__koleksi:
            if existing.item_id.lower() == item.item_id.lower():
                print(f"[Gagal] ID '{item.item_id}' sudah terdaftar di katalog.")
                return False

        self.__koleksi.append(item)
        print(f"[Berhasil] Menambahkan: {item.judul} ({item.item_id})")
        return True

    def tampilkan_item_tersedia(self) -> list[LibraryItem]:
        """Menampilkan dan mengembalikan daftar item yang berstatus tersedia.

        Returns:
            list[LibraryItem]: Daftar item yang sedang tidak dipinjam.
        """
        item_tersedia = [item for item in self.__koleksi if not item.is_dipinjam]

        print(f"\n=== KATALOG ITEM TERSEDIA ({self._nama_perpustakaan}) ===")
        if not item_tersedia:
            print("Tidak ada item yang tersedia saat ini.")
            return item_tersedia

        for indeks, item in enumerate(item_tersedia, start=1):
            print(f"{indeks}. {item.get_detail()}")
        return item_tersedia

    def cari_item(self, kata_kunci: str) -> list[LibraryItem]:
        """Mencari item berdasarkan kecocokan ID atau potongan judul.

        Args:
            kata_kunci (str): ID item atau kata kunci judul yang dicari.

        Returns:
            list[LibraryItem]: Daftar item yang cocok dengan pencarian.
        """
        keyword = kata_kunci.strip().lower()
        hasil = [
            item
            for item in self.__koleksi
            if keyword == item.item_id.lower() or keyword in item.judul.lower()
        ]

        print(f"\n=== HASIL PENCARIAN UNTUK: '{kata_kunci}' ===")
        if not hasil:
            print("Item tidak ditemukan.")
            return hasil

        for indeks, item in enumerate(hasil, start=1):
            print(f"{indeks}. {item.get_detail()}")
        return hasil

    def pinjam_item(self, item_id: str) -> bool:
        """Menandai item sebagai sedang dipinjam berdasarkan ID.

        Args:
            item_id (str): Kode unik item yang ingin dipinjam.

        Returns:
            bool: True jika peminjaman berhasil, False jika gagal.
        """
        for item in self.__koleksi:
            if item.item_id.lower() == item_id.lower():
                if item.is_dipinjam:
                    print(f"[Info] Item '{item.judul}' sedang dipinjam.")
                    return False
                item.is_dipinjam = True
                print(f"[Pinjam] '{item.judul}' ({item.item_id}) berhasil dipinjam.")
                return True

        print(f"[Gagal] Item dengan ID '{item_id}' tidak ditemukan.")
        return False

    def kembalikan_item(self, item_id: str) -> bool:
        """Mengembalikan status item menjadi tersedia berdasarkan ID.

        Args:
            item_id (str): Kode unik item yang dikembalikan.

        Returns:
            bool: True jika pengembalian berhasil, False jika gagal.
        """
        for item in self.__koleksi:
            if item.item_id.lower() == item_id.lower():
                if not item.is_dipinjam:
                    print(f"[Info] Item '{item.judul}' memang sudah tersedia.")
                    return False
                item.is_dipinjam = False
                print(
                    f"[Kembali] '{item.judul}' ({item.item_id}) telah dikembalikan."
                )
                return True

        print(f"[Gagal] Item dengan ID '{item_id}' tidak ditemukan.")
        return False