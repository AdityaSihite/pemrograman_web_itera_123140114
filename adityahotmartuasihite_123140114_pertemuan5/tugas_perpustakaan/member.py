"""Modul definisi class Member untuk merepresentasikan anggota perpustakaan."""

from library_item import LibraryItem


class Member:
    """Class yang merepresentasikan anggota perpustakaan."""

    def __init__(self, member_id: str, nama: str) -> None:
        """Menginisialisasi data anggota perpustakaan.

        Args:
            member_id (str): Nomor identitas unik anggota.
            nama (str): Nama lengkap anggota.
        """
        self._member_id = member_id
        self._nama = nama
        self.__daftar_pinjaman: list[LibraryItem] = []

    @property
    def member_id(self) -> str:
        """Mengembalikan ID anggota (read-only)."""
        return self._member_id

    @property
    def nama(self) -> str:
        """Mengembalikan nama anggota."""
        return self._nama

    @nama.setter
    def nama(self, nama_baru: str) -> None:
        """Mengubah nama anggota dengan validasi tidak boleh kosong."""
        if not nama_baru.strip():
            raise ValueError("Nama anggota tidak boleh kosong.")
        self._nama = nama_baru.strip()

    @property
    def jumlah_pinjaman(self) -> int:
        """Mengembalikan jumlah item yang sedang dipinjam anggota."""
        return len(self.__daftar_pinjaman)

    def tambah_pinjaman(self, item: LibraryItem) -> None:
        """Mencatat item ke daftar pinjaman anggota."""
        if item not in self.__daftar_pinjaman:
            self.__daftar_pinjaman.append(item)

    def hapus_pinjaman(self, item: LibraryItem) -> None:
        """Menghapus item dari daftar pinjaman saat dikembalikan."""
        if item in self.__daftar_pinjaman:
            self.__daftar_pinjaman.remove(item)

    def get_info_member(self) -> str:
        """Mengembalikan ringkasan profil dan status pinjaman anggota."""
        judul_pinjaman = (
            ", ".join(item.judul for item in self.__daftar_pinjaman)
            if self.__daftar_pinjaman
            else "Tidak ada"
        )
        return (
            f"ID: {self._member_id} | Nama: {self._nama} | "
            f"Jumlah Pinjaman: {self.jumlah_pinjaman} ({judul_pinjaman})"
        )