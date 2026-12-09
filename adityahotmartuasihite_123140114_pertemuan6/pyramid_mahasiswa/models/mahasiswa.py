"""Model SQLAlchemy ORM untuk tabel mahasiswa."""

from sqlalchemy import Column, Integer, Text
from .meta import Base


class Mahasiswa(Base):
    """Representasi entitas Mahasiswa pada database PostgreSQL."""

    __tablename__ = 'mahasiswa'

    id = Column(Integer, primary_key=True, autoincrement=True)
    nim = Column(Text, unique=True, nullable=False)
    nama = Column(Text, nullable=False)
    jurusan = Column(Text, nullable=False)

    def to_dict(self) -> dict:
        """Mengonversi objek Mahasiswa menjadi dictionary JSON."""
        return {
            'id': self.id,
            'nim': self.nim,
            'nama': self.nama,
            'jurusan': self.jurusan,
        }