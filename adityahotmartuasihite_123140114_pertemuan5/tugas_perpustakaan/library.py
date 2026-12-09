"""Modul pengelolaan koleksi dan anggota perpustakaan melalui class Library."""

from library_item import LibraryItem
from member import Member


class Library:
    """Class pengelola koleksi item dan anggota di dalam perpustakaan."""

    def __init__(self, nama_perpustakaan: str) -> None:
        """Menginisialisasi objek perpustakaan."""
        self._nama_perpustakaan = nama_perpustakaan
        self.__koleksi: list[LibraryItem] = []
        self.__anggota: list[Member] = []

    @property
    def nama_perpustakaan(self) -> str:
        """Mengembalikan nama perpustakaan."""
        return self._nama_perpustakaan

    def tambah_item(self, item: LibraryItem) -> bool:
        """Menambahkan item baru ke dalam koleksi private __koleksi."""
        if not isinstance(item, LibraryItem):
            raise TypeError("Item harus merupakan turunan dari class LibraryItem.")

        for existing in self.__koleksi:
            if existing.item_id.lower() == item.item_id.lower():
                print(f"[Gagal] ID '{item.item_id}' sudah terdaftar di katalog.")
                return False

        self.__koleksi.append(item)
        print(f"[Berhasil] Menambahkan item: {item.judul} ({item.item_id})")
        return True

    def daftar_member(self, member: Member) -> bool:
        """Mendaftarkan anggota baru ke perpustakaan."""
        if not isinstance(member, Member):
            raise TypeError("Objek harus merupakan instance dari class Member.")

        for existing in self.__anggota:
            if existing.member_id.lower() == member.member_id.lower():
                print(f"[Gagal] Member ID '{member.member_id}' sudah terdaftar.")
                return False

        self.__anggota.append(member)
        print(f"[Berhasil] Mendaftarkan anggota: {member.nama} ({member.member_id})")
        return True

    def tampilkan_item_tersedia(self) -> list[LibraryItem]:
        """Menampilkan dan mengembalikan daftar item yang berstatus tersedia."""
        item_tersedia = [item for item in self.__koleksi if not item.is_dipinjam]

        print(f"\n=== KATALOG ITEM TERSEDIA ({self._nama_perpustakaan}) ===")
        if not item_tersedia:
            print("Tidak ada item yang tersedia saat ini.")
            return item_tersedia

        for indeks, item in enumerate(item_tersedia, start=1):
            print(f"{indeks}. {item.get_detail()}")
        return item_tersedia

    def cari_item(self, kata_kunci: str) -> list[LibraryItem]:
        """Mencari item berdasarkan kecocokan ID atau potongan judul."""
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

    def _cari_member_by_id(self, member_id: str) -> Member | None:
        """Helper internal untuk mencari objek Member berdasarkan ID."""
        for member in self.__anggota:
            if member.member_id.lower() == member_id.lower():
                return member
        return None

    def pinjam_item(self, item_id: str, member_id: str) -> bool:
        """Memproses peminjaman item oleh anggota tertentu."""
        member = self._cari_member_by_id(member_id)
        if member is None:
            print(f"[Gagal] Anggota dengan ID '{member_id}' tidak ditemukan.")
            return False

        for item in self.__koleksi:
            if item.item_id.lower() == item_id.lower():
                if item.is_dipinjam:
                    print(f"[Info] Item '{item.judul}' sedang dipinjam.")
                    return False
                item.is_dipinjam = True
                member.tambah_pinjaman(item)
                print(
                    f"[Pinjam] '{item.judul}' ({item.item_id}) dipinjam oleh "
                    f"{member.nama} ({member.member_id})."
                )
                return True

        print(f"[Gagal] Item dengan ID '{item_id}' tidak ditemukan.")
        return False

    def kembalikan_item(self, item_id: str, member_id: str) -> bool:
        """Memproses pengembalian item dari anggota."""
        member = self._cari_member_by_id(member_id)
        if member is None:
            print(f"[Gagal] Anggota dengan ID '{member_id}' tidak ditemukan.")
            return False

        for item in self.__koleksi:
            if item.item_id.lower() == item_id.lower():
                if not item.is_dipinjam:
                    print(f"[Info] Item '{item.judul}' memang sudah tersedia.")
                    return False
                item.is_dipinjam = False
                member.hapus_pinjaman(item)
                print(
                    f"[Kembali] '{item.judul}' ({item.item_id}) dikembalikan oleh "
                    f"{member.nama}."
                )
                return True

        print(f"[Gagal] Item dengan ID '{item_id}' tidak ditemukan.")
        return False