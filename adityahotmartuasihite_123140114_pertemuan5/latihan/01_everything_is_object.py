"""Demonstrasi bahwa segala entitas di Python adalah objek."""
angka = 42
teks = "Python OOP"
daftar = [1, 2, 3]

for obj in (angka, teks, daftar):
    print(f"Nilai: {obj!r} | Tipe: {type(obj)} | ID Memori: {id(obj)}")