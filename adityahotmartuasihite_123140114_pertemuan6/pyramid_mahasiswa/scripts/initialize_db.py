"""Skrip inisialisasi dan seeding data awal database."""

import argparse
import sys
from pyramid.paster import bootstrap, setup_logging
from sqlalchemy.exc import OperationalError

from .. import models


def setup_models(dbsession):
    """Menambahkan data awal Mahasiswa dan minimal 3 data Matakuliah."""
    if dbsession.query(models.Mahasiswa).count() == 0:
        daftar_mhs = [
            models.Mahasiswa(
                nim='123140114',
                nama='Aditya Hot Martua Sihite',
                jurusan='Teknik Informatika',
            ),
            models.Mahasiswa(
                nim='123140021',
                nama='Rizky Pratama',
                jurusan='Teknik Informatika',
            ),
        ]
        dbsession.add_all(daftar_mhs)

    if dbsession.query(models.Matakuliah).count() == 0:
        daftar_mk = [
            models.Matakuliah(
                kode_mk='IF2110',
                nama_mk='Algoritma dan Struktur Data',
                sks=4,
                semester=3,
            ),
            models.Matakuliah(
                kode_mk='IF3140',
                nama_mk='Basis Data',
                sks=3,
                semester=4,
            ),
            models.Matakuliah(
                kode_mk='IF2522014',
                nama_mk='Pengembangan Aplikasi Web',
                sks=3,
                semester=5,
            ),
        ]
        dbsession.add_all(daftar_mk)


def parse_args(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument('config_uri', help='Configuration file, e.g., development.ini')
    return parser.parse_args(argv[1:])


def main(argv=sys.argv):
    args = parse_args(argv)
    setup_logging(args.config_uri)
    env = bootstrap(args.config_uri)
    try:
        with env['request'].tm:
            dbsession = env['request'].dbsession
            setup_models(dbsession)
        print("Seeding data Mahasiswa dan Matakuliah berhasil dijalankan.")
    except OperationalError:
        print("Gagal terhubung ke database PostgreSQL. Periksa sqlalchemy.url di development.ini.")
    finally:
        env['closer']()