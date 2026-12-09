"""Demonstrasi pewarisan (inheritance) dari parent class ke child class."""
class Kendaraan:
    def __init__(self, merk: str) -> None:
        self.merk = merk

    def info(self) -> str:
        return f"Kendaraan merk {self.merk}"

class Motor(Kendaraan):
    def __init__(self, merk: str, cc: int) -> None:
        super().__init__(merk)
        self.cc = cc

    def info(self) -> str:
        return f"Motor {self.merk} {self.cc}cc"

print(Motor("Honda", 150).info())