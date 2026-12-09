"""Entry point aplikasi Pyramid untuk RESTful API Mahasiswa dan Matakuliah."""

from pyramid.config import Configurator


def main(global_config, **settings):
    """Mengembalikan aplikasi WSGI Pyramid yang telah dikonfigurasi."""
    with Configurator(settings=settings) as config:
        config.include('pyramid_jinja2')
        config.include('.models')
        config.include('.routes')
        config.scan()
    return config.make_wsgi_app()