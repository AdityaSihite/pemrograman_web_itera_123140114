"""Perbandingan pendekatan prosedural dan OOP sederhana."""
# Pendekatan Prosedural
def hitung_luas_prosedural(panjang: float, lebar: float) -> float:
    return panjang * lebar

# Pendekatan OOP
class PersegiPanjang:
    def __init__(self, panjang: float, lebar: float) -> None:
        self.panjang = panjang
        self.lebar = lebar

    def hitung_luas(self) -> float:
        return self.panjang * self.lebar

print("Prosedural:", hitung_luas_prosedural(5, 3))
print("OOP       :", PersegiPanjang(5, 3).hitung_luas())