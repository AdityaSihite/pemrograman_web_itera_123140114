"""Demonstrasi encapsulation menggunakan private attribute dan @property."""
class RekeningBank:
    def __init__(self, pemilik: str, saldo_awal: int) -> None:
        self.pemilik = pemilik
        self.__saldo = saldo_awal

    @property
    def saldo(self) -> int:
        return self.__saldo

    def setor(self, jumlah: int) -> None:
        if jumlah > 0:
            self.__saldo += jumlah

rek = RekeningBank("Aditya", 100000)
rek.setor(50000)
print(f"Saldo {rek.pemilik}: Rp{rek.saldo:,}")