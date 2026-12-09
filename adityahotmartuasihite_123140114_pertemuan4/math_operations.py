"""Modul operasi matematika untuk geometri dan konversi suhu."""

PI = 3.14159


def luas_persegi(sisi: float) -> float:
    """Menghitung luas bangun datar persegi.

    Args:
        sisi (float): Panjang sisi persegi.

    Returns:
        float: Luas persegi.
    """
    return sisi * sisi


def keliling_persegi(sisi: float) -> float:
    """Menghitung keliling bangun datar persegi.

    Args:
        sisi (float): Panjang sisi persegi.

    Returns:
        float: Keliling persegi.
    """
    return 4 * sisi


def luas_persegi_panjang(panjang: float, lebar: float) -> float:
    """Menghitung luas bangun datar persegi panjang.

    Args:
        panjang (float): Ukuran panjang persegi panjang.
        lebar (float): Ukuran lebar persegi panjang.

    Returns:
        float: Luas persegi panjang.
    """
    return panjang * lebar


def keliling_persegi_panjang(panjang: float, lebar: float) -> float:
    """Menghitung keliling bangun datar persegi panjang.

    Args:
        panjang (float): Ukuran panjang persegi panjang.
        lebar (float): Ukuran lebar persegi panjang.

    Returns:
        float: Keliling persegi panjang.
    """
    return 2 * (panjang + lebar)


def luas_lingkaran(jari_jari: float) -> float:
    """Menghitung luas bangun datar lingkaran menggunakan konstanta PI.

    Args:
        jari_jari (float): Panjang jari-jari lingkaran.

    Returns:
        float: Luas lingkaran.
    """
    return PI * jari_jari * jari_jari


def keliling_lingkaran(jari_jari: float) -> float:
    """Menghitung keliling bangun datar lingkaran menggunakan konstanta PI.

    Args:
        jari_jari (float): Panjang jari-jari lingkaran.

    Returns:
        float: Keliling lingkaran.
    """
    return 2 * PI * jari_jari


def celsius_ke_fahrenheit(celsius: float) -> float:
    """Mengonversi suhu dari skala Celsius ke skala Fahrenheit.

    Args:
        celsius (float): Nilai suhu dalam derajat Celsius.

    Returns:
        float: Nilai suhu dalam derajat Fahrenheit.
    """
    return (celsius * 9 / 5) + 32


def celsius_ke_kelvin(celsius: float) -> float:
    """Mengonversi suhu dari skala Celsius ke skala Kelvin.

    Args:
        celsius (float): Nilai suhu dalam derajat Celsius.

    Returns:
        float: Nilai suhu dalam skala Kelvin.
    """
    return celsius + 273.15