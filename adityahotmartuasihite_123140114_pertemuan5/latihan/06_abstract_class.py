"""Demonstrasi abstract base class menggunakan modul abc."""
from abc import ABC, abstractmethod

class BangunDatar(ABC):
    @abstractmethod
    def luas(self) -> float:
        pass

class Persegi(BangunDatar):
    def __init__(self, sisi: float) -> None:
        self.sisi = sisi

    def luas(self) -> float:
        return self.sisi * self.sisi

print("Luas persegi:", Persegi(4).luas())