"""Demonstrasi pembuatan class, atribut instance, dan object."""
class Mahasiswa:
    def __init__(self, nama: str, nim: str) -> None:
        self.nama = nama
        self.nim = nim

    def perkenalan(self) -> str:
        return f"Halo, saya {self.nama} ({self.nim})"

mhs = Mahasiswa("Aditya Hot Martua Sihite", "123140114")
print(mhs.perkenalan())