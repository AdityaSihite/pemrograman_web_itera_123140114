"""Konfigurasi URL Dispatch untuk aplikasi Pyramid."""


def includeme(config):
    """Mendaftarkan seluruh route dan predikat request_method."""
    config.add_route('home', '/')

    # Endpoints Mahasiswa
    config.add_route('get_all_mahasiswa', '/api/mahasiswa', request_method='GET')
    config.add_route('create_mahasiswa', '/api/mahasiswa', request_method='POST')
    config.add_route('get_mahasiswa', '/api/mahasiswa/{id}', request_method='GET')
    config.add_route('update_mahasiswa', '/api/mahasiswa/{id}', request_method='PUT')
    config.add_route('delete_mahasiswa', '/api/mahasiswa/{id}', request_method='DELETE')

    # Endpoints Matakuliah
    config.add_route('get_all_matakuliah', '/api/matakuliah', request_method='GET')
    config.add_route('create_matakuliah', '/api/matakuliah', request_method='POST')
    config.add_route('get_matakuliah', '/api/matakuliah/{id}', request_method='GET')
    config.add_route('update_matakuliah', '/api/matakuliah/{id}', request_method='PUT')
    config.add_route('delete_matakuliah', '/api/matakuliah/{id}', request_method='DELETE')