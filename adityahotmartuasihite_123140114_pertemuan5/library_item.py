"""Modul definisi abstract class LibraryItem serta subclass Book dan Magazine."""

from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Abstract base class untuk seluruh koleksi item di perpustakaan."""

    def __init__(self, item_id: str, judul: str, tahun_terbit: int) -> None:
        """Menginisialisasi atribut dasar item perpustakaan.

        Args:
            item_id (str): Kode identitas unik item.
            judul (str): Judul buku atau majalah.
            tahun_terbit (int): Tahun terbit item.
        """
        self._item_id = item_id
        self._judul = judul
        self._tahun_terbit = tahun_terbit
        self.__is_dipinjam = False

    @property
    def item_id(self) -> str:
        """Mengembalikan ID unik item (read-only property)."""
        return self._item_id

    @property
    def judul(self) -> str:
        """Mengembalikan judul item (read-only property)."""
        return self._judul

    @property
    def tahun_terbit(self) -> int:
        """Mengembalikan tahun terbit item (read-only property)."""
        return self._tahun_terbit

    @property
    def is_dipinjam(self) -> bool:
        """Mengembalikan status peminjaman item (True jika sedang dipinjam)."""
        return self.__is_dipinjam

    @is_dipinjam.setter
    def is_dipinjam(self, status: bool) -> None:
        """Mengubah status peminjaman item dengan validasi tipe boolean.

        Args:
            status (bool): Status baru peminjaman item.

        Raises:
            ValueError: Jika nilai status bukan bertipe bool.
        """
        if not isinstance(status, bool):
            raise ValueError("Status peminjaman harus berupa boolean (True/False).")
        self.__is_dipinjam = status

    @abstractmethod
    def get_detail(self) -> str:
        """Mengembalikan informasi lengkap item perpustakaan."""

    @abstractmethod
    def hitung_denda(self, hari_terlambat: int) -> int:
        """Menghitung total denda keterlambatan pengembalian item.

        Args:
            hari_terlambat (int): Jumlah hari keterlambatan.

        Returns:
            int: Nominal denda dalam Rupiah.
        """

    def __str__(self) -> str:
        """Representasi string item menggunakan method polimorfik get_detail."""
        return self.get_detail()


class Book(LibraryItem):
    """Subclass yang merepresentasikan koleksi buku perpustakaan."""

    TARIF_DENDA_HARIAN = 2000

    def __init__(
        self,
        item_id: str,
        judul: str,
        tahun_terbit: int,
        penulis: str,
        jumlah_halaman: int,
    ) -> None:
        """Menginisialisasi objek Book.

        Args:
            item_id (str): Kode unik buku.
            judul (str): Judul buku.
            tahun_terbit (int): Tahun terbit buku.
            penulis (str): Nama penulis buku.
            jumlah_halaman (int): Total halaman buku.
        """
        super().__init__(item_id, judul, tahun_terbit)
        self._penulis = penulis
        self._jumlah_halaman = jumlah_halaman

    @property
    def penulis(self) -> str:
        """Mengembalikan nama penulis buku."""
        return self._penulis

    @property
    def jumlah_halaman(self) -> int:
        """Mengembalikan jumlah halaman buku."""
        return self._jumlah_halaman

    def get_detail(self) -> str:
        """Mengembalikan detail informasi buku beserta status ketersediaannya."""
        status = "Dipinjam" if self.is_dipinjam else "Tersedia"
        return (
            f"[BUKU]    ID: {self._item_id} | Judul: {self._judul} | "
            f"Penulis: {self._penulis} | Tahun: {self._tahun_terbit} | "
            f"Halaman: {self._jumlah_halaman} | Status: {status}"
        )

    def hitung_denda(self, hari_terlambat: int) -> int:
        """Menghitung denda keterlambatan buku (Rp2.000/hari)."""
        if hari_terlambat <= 0:
            return 0
        return hari_terlambat * self.TARIF_DENDA_HARIAN


class Magazine(LibraryItem):
    """Subclass yang merepresentasikan koleksi majalah perpustakaan."""

    TARIF_DENDA_HARIAN = 1000

    def __init__(
        self,
        item_id: str,
        judul: str,
        tahun_terbit: int,
        edisi: str,
        penerbit: str,
    ) -> None:
        """Menginisialisasi objek Magazine.

        Args:
            item_id (str): Kode unik majalah.
            judul (str): Nama/judul majalah.
            tahun_terbit (int): Tahun terbit majalah.
            edisi (str): Nomor atau bulan edisi terbit.
            penerbit (str): Nama institusi/perusahaan penerbit.
        """
        super().__init__(item_id, judul, tahun_terbit)
        self._edisi = edisi
        self._penerbit = penerbit

    @property
    def edisi(self) -> str:
        """Mengembalikan keterangan edisi majalah."""
        return self._edisi

    @property
    def penerbit(self) -> str:
        """Mengembalikan nama penerbit majalah."""
        return self._penerbit

    def get_detail(self) -> str:
        """Mengembalikan detail informasi majalah beserta status ketersediaannya."""
        status = "Dipinjam" if self.is_dipinjam else "Tersedia"
        return (
            f"[MAJALAH] ID: {self._item_id} | Judul: {self._judul} | "
            f"Edisi: {self._edisi} | Penerbit: {self._penerbit} | "
            f"Tahun: {self._tahun_terbit} | Status: {status}"
        )

    def hitung_denda(self, hari_terlambat: int) -> int:
        """Menghitung denda keterlambatan majalah (Rp1.000/hari)."""
        if hari_terlambat <= 0:
            return 0
        return hari_terlambat * self.TARIF_DENDA_HARIAN