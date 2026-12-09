"""Model SQLAlchemy ORM untuk tabel matakuliah."""

from sqlalchemy import Column, Integer, Text
from .meta import Base


class Matakuliah(Base):
    """Representasi entitas Matakuliah pada database PostgreSQL."""

    __tablename__ = 'matakuliah'

    id = Column(Integer, primary_key=True, autoincrement=True)
    kode_mk = Column(Text, unique=True, nullable=False)
    nama_mk = Column(Text, nullable=False)
    sks = Column(Integer, nullable=False)
    semester = Column(Integer, nullable=False)

    def to_dict(self) -> dict:
        """Mengonversi objek Matakuliah menjadi dictionary JSON."""
        return {
            'id': self.id,
            'kode_mk': self.kode_mk,
            'nama_mk': self.nama_mk,
            'sks': self.sks,
            'semester': self.semester,
        }