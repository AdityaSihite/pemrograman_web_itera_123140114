from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.view import view_config
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from ..models import Mahasiswa


def _serialize_mahasiswa(mhs):
    return {
        'id': mhs.id,
        'nim': mhs.nim,
        'nama': mhs.nama,
        'jurusan': mhs.jurusan,
    }


@view_config(route_name='get_all_mahasiswa', request_method='GET', renderer='json')
def list_mahasiswa(request):
    try:
        items = request.dbsession.query(Mahasiswa).order_by(Mahasiswa.id.asc()).all()
        return {
            'status': 'success',
            'data': [_serialize_mahasiswa(m) for m in items],
        }
    except SQLAlchemyError:
        request.response.status = 500
        return {'status': 'error', 'message': 'Terjadi kesalahan pada database.'}


@view_config(route_name='get_mahasiswa', request_method='GET', renderer='json')
def get_mahasiswa(request):
    try:
        mhs_id = int(request.matchdict['id'])
    except (KeyError, ValueError):
        raise HTTPBadRequest(json_body={'status': 'error', 'message': 'ID mahasiswa tidak valid.'})

    try:
        mhs = request.dbsession.query(Mahasiswa).filter_by(id=mhs_id).first()
        if mhs is None:
            raise HTTPNotFound(json_body={'status': 'error', 'message': 'Mahasiswa tidak ditemukan.'})
        return {
            'status': 'success',
            'data': _serialize_mahasiswa(mhs),
        }
    except (HTTPBadRequest, HTTPNotFound):
        raise
    except SQLAlchemyError:
        request.response.status = 500
        return {'status': 'error', 'message': 'Terjadi kesalahan pada database.'}


@view_config(route_name='create_mahasiswa', request_method='POST', renderer='json')
def create_mahasiswa(request):
    try:
        payload = request.json_body
    except Exception:
        raise HTTPBadRequest(json_body={'status': 'error', 'message': 'Format JSON tidak valid.'})

    nim = str(payload.get('nim', '')).strip()
    nama = str(payload.get('nama', '')).strip()
    jurusan = str(payload.get('jurusan', '')).strip()

    if not nim or not nama or not jurusan:
        raise HTTPBadRequest(
            json_body={'status': 'error', 'message': 'Field nim, nama, dan jurusan wajib diisi.'}
        )

    try:
        mhs = Mahasiswa(nim=nim, nama=nama, jurusan=jurusan)
        request.dbsession.add(mhs)
        request.dbsession.flush()
        request.response.status = 201
        return {
            'status': 'success',
            'message': 'Mahasiswa berhasil ditambahkan.',
            'data': _serialize_mahasiswa(mhs),
        }
    except IntegrityError:
        request.dbsession.rollback()
        raise HTTPBadRequest(
            json_body={'status': 'error', 'message': 'NIM sudah terdaftar.'}
        )
    except SQLAlchemyError:
        request.response.status = 500
        return {'status': 'error', 'message': 'Terjadi kesalahan pada database.'}


@view_config(route_name='update_mahasiswa', request_method='PUT', renderer='json')
def update_mahasiswa(request):
    try:
        mhs_id = int(request.matchdict['id'])
    except (KeyError, ValueError):
        raise HTTPBadRequest(json_body={'status': 'error', 'message': 'ID mahasiswa tidak valid.'})

    try:
        payload = request.json_body
    except Exception:
        raise HTTPBadRequest(json_body={'status': 'error', 'message': 'Format JSON tidak valid.'})

    try:
        mhs = request.dbsession.query(Mahasiswa).filter_by(id=mhs_id).first()
        if mhs is None:
            raise HTTPNotFound(json_body={'status': 'error', 'message': 'Mahasiswa tidak ditemukan.'})

        if 'nim' in payload:
            nim = str(payload['nim']).strip()
            if not nim:
                raise HTTPBadRequest(json_body={'status': 'error', 'message': 'NIM tidak boleh kosong.'})
            mhs.nim = nim

        if 'nama' in payload:
            nama = str(payload['nama']).strip()
            if not nama:
                raise HTTPBadRequest(json_body={'status': 'error', 'message': 'Nama tidak boleh kosong.'})
            mhs.nama = nama

        if 'jurusan' in payload:
            jurusan = str(payload['jurusan']).strip()
            if not jurusan:
                raise HTTPBadRequest(json_body={'status': 'error', 'message': 'Jurusan tidak boleh kosong.'})
            mhs.jurusan = jurusan

        request.dbsession.flush()
        return {
            'status': 'success',
            'message': 'Mahasiswa berhasil diperbarui.',
            'data': _serialize_mahasiswa(mhs),
        }
    except (HTTPBadRequest, HTTPNotFound):
        raise
    except IntegrityError:
        request.dbsession.rollback()
        raise HTTPBadRequest(json_body={'status': 'error', 'message': 'NIM sudah terdaftar.'})
    except SQLAlchemyError:
        request.response.status = 500
        return {'status': 'error', 'message': 'Terjadi kesalahan pada database.'}


@view_config(route_name='delete_mahasiswa', request_method='DELETE', renderer='json')
def delete_mahasiswa(request):
    try:
        mhs_id = int(request.matchdict['id'])
    except (KeyError, ValueError):
        raise HTTPBadRequest(json_body={'status': 'error', 'message': 'ID mahasiswa tidak valid.'})

    try:
        mhs = request.dbsession.query(Mahasiswa).filter_by(id=mhs_id).first()
        if mhs is None:
            raise HTTPNotFound(json_body={'status': 'error', 'message': 'Mahasiswa tidak ditemukan.'})

        data = _serialize_mahasiswa(mhs)
        request.dbsession.delete(mhs)
        request.dbsession.flush()
        return {
            'status': 'success',
            'message': 'Mahasiswa berhasil dihapus.',
            'data': data,
        }
    except (HTTPBadRequest, HTTPNotFound):
        raise
    except SQLAlchemyError:
        request.response.status = 500
        return {'status': 'error', 'message': 'Terjadi kesalahan pada database.'}