import sys

from pyramid.paster import get_appsettings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from katalog_api.models import Category, Product


def main(argv=sys.argv):
    config_uri = argv[1] if len(argv) > 1 else "development.ini"
    settings = get_appsettings(config_uri)
    engine = create_engine(settings["sqlalchemy.url"])
    Session = sessionmaker(bind=engine)
    session = Session()

    try:
        if session.query(Category).count() == 0:
            buku = Category(name="Buku Edukasi", description="Buku bacaan, latihan menulis, dan coding anak")
            kuliner = Category(name="Kuliner Beku", description="Makanan siap santap berbasis frozen food")
            session.add_all([buku, kuliner])
            session.flush()

            session.add_all([
                Product(
                    category_id=buku.id,
                    sku="BK-ACPM-01",
                    name="Buku Membaca Anak Cerdas Pintar (ACPM)",
                    price=45000,
                    stock=25,
                ),
                Product(
                    category_id=buku.id,
                    sku="BK-COD-02",
                    name="Buku Coding Anak Unplugged Set",
                    price=65000,
                    stock=15,
                ),
                Product(
                    category_id=kuliner.id,
                    sku="FZ-PIZ-SMK",
                    name="Frozen Neapolitan Pizza Smoke Beef",
                    price=55000,
                    stock=12,
                ),
            ])
            session.commit()
            print("Seeding data Category dan Product berhasil.")
        else:
            print("Data sudah ada, seeding dilewati.")
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
