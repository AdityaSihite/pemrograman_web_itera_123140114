from setuptools import find_packages, setup

requires = [
    "pyramid",
    "pyramid_tm",
    "waitress",
    "SQLAlchemy",
    "psycopg2-binary",
    "alembic",
    "marshmallow",
    "zope.sqlalchemy",
]

tests_require = [
    "pytest",
    "WebTest",
]

setup(
    name="katalog_api",
    version="0.1.0",
    packages=find_packages(exclude=["tests"]),
    include_package_data=True,
    install_requires=requires,
    extras_require={
        "testing": tests_require,
    },
    entry_points={
        "paste.app_factory": [
            "main = katalog_api:main",
        ],
        "console_scripts": [
            "seed_katalog_db = katalog_api.scripts.seed_db:main",
        ],
    },
)
