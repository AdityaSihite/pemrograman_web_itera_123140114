import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from webtest import TestApp

from katalog_api import main
from katalog_api.models import Base, Category, Product


@pytest.fixture()
def db_testapp(tmp_path):
    db_file = tmp_path / "test_katalog.db"
    settings = {
        "sqlalchemy.url": f"sqlite:///{db_file}",
    }
    engine = create_engine(settings["sqlalchemy.url"], future=True)
    Base.metadata.create_all(engine)

    Session = sessionmaker(bind=engine)
    session = Session()
    cat = Category(name="Alat Tulis", description="Kategori uji")
    session.add(cat)
    session.flush()
    prod = Product(
        category_id=cat.id,
        sku="AT-001",
        name="Pulpen Gel",
        price=5000,
        stock=20,
    )
    session.add(prod)
    session.commit()

    cat_id = cat.id
    prod_id = prod.id
    session.close()

    app = main({}, **settings)
    return TestApp(app), cat_id, prod_id
