"""Demonstrasi polymorphism melalui method overriding."""
class Hewan:
    def bersuara(self) -> str:
        return "..."

class Kucing(Hewan):
    def bersuara(self) -> str:
        return "Meong"

class Anjing(Hewan):
    def bersuara(self) -> str:
        return "Guk"

for h in (Kucing(), Anjing()):
    print(f"{h.__class__.__name__}: {h.bersuara()}")