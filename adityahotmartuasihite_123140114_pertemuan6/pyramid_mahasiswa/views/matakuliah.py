"""View controller RESTful API CRUD untuk entitas Matakuliah."""

from pyramid.view import view_config
from sqlalchemy.exc import DBAPIError
from ..models import Matakuliah


def _validasi_integer_positif(nilai, nama_field: str) -> tuple[int | None, str | None]:
    """Memvalidasi bahwa nilai bertipe integer dan bernilai lebih dari 0."""
    if isinstance(nilai, bool):
        return None, f"Field '{nama_field}' harus bertipe integer."
    try:
        angka = int(nilai)
    except (ValueError, TypeError):
        return None, f"Field '{nama_field}' harus bertipe integer."

    if angka <= 0:
        return None, f"Field '{nama_field}' harus lebih besar dari 0 (tidak boleh negatif atau nol)."

    return angka, None


@view_config(route_name='get_all_matakuliah', renderer='json')
def get_all_matakuliah(request):
    """GET /api/matakuliah -> Menampilkan seluruh daftar mata kuliah."""
    try:
        daftar_mk = (
            request.dbsession.query(Matakuliah)
            .order_by(Matakuliah.id.asc())
            .all()
        )
        return {
            'status': 'success',
            'data': [mk.to_dict() for mk in daftar_mk],
        }
    except DBAPIError:
        request.response.status = 500
        return {'status': 'error', 'message': 'Terjadi kesalahan pada database.'}


@view_config(route_name='get_matakuliah', renderer='json')
def get_matakuliah(request):
    """GET /api/matakuliah/{id} -> Menampilkan detail mata kuliah berdasarkan ID."""
    try:
        mk_id = int(request.matchdict['id'])
    except ValueError:
        request.response.status = 400
        return {'status': 'error', 'message': 'ID mata kuliah harus berupa angka.'}

    mk = request.dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if mk is None:
        request.response.status = 404
        return {'status': 'error', 'message': f'Matakuliah dengan ID {mk_id} tidak ditemukan.'}

    return {
        'status': 'success',
        'data': mk.to_dict(),
    }


@view_config(route_name='create_matakuliah', renderer='json')
def create_matakuliah(request):
    """POST /api/matakuliah -> Menambahkan data mata kuliah baru."""
    try:
        payload = request.json_body
    except ValueError:
        request.response.status = 400
        return {'status': 'error', 'message': 'Format JSON body tidak valid.'}

    for field in ('kode_mk', 'nama_mk', 'sks', 'semester'):
        if field not in payload or payload[field] is None or str(payload[field]).strip() == '':
            request.response.status = 400
            return {'status': 'error', 'message': f"Field wajib '{field}' tidak boleh kosong."}

    kode_mk = str(payload['kode_mk']).strip()
    nama_mk = str(payload['nama_mk']).strip()

    sks, err_sks = _validasi_integer_positif(payload['sks'], 'sks')
    if err_sks:
        request.response.status = 400
        return {'status': 'error', 'message': err_sks}

    semester, err_sem = _validasi_integer_positif(payload['semester'], 'semester')
    if err_sem:
        request.response.status = 400
        return {'status': 'error', 'message': err_sem}

    duplikat = request.dbsession.query(Matakuliah).filter_by(kode_mk=kode_mk).first()
    if duplikat is not None:
        request.response.status = 400
        return {'status': 'error', 'message': f"Kode mata kuliah '{kode_mk}' sudah terdaftar."}

    mk_baru = Matakuliah(
        kode_mk=kode_mk,
        nama_mk=nama_mk,
        sks=sks,
        semester=semester,
    )
    request.dbsession.add(mk_baru)
    request.dbsession.flush()

    return {
        'status': 'success',
        'message': 'Data mata kuliah berhasil ditambahkan.',
        'data': mk_baru.to_dict(),
    }


@view_config(route_name='update_matakuliah', renderer='json')
def update_matakuliah(request):
    """PUT /api/matakuliah/{id} -> Memperbarui data mata kuliah yang ada."""
    try:
        mk_id = int(request.matchdict['id'])
    except ValueError:
        request.response.status = 400
        return {'status': 'error', 'message': 'ID mata kuliah harus berupa angka.'}

    mk = request.dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if mk is None:
        request.response.status = 404
        return {'status': 'error', 'message': f'Matakuliah dengan ID {mk_id} tidak ditemukan.'}

    try:
        payload = request.json_body
    except ValueError:
        request.response.status = 400
        return {'status': 'error', 'message': 'Format JSON body tidak valid.'}

    if 'kode_mk' in payload:
        kode_baru = str(payload['kode_mk']).strip()
        if not kode_baru:
            request.response.status = 400
            return {'status': 'error', 'message': "Field 'kode_mk' tidak boleh kosong."}
        cek_kode = (
            request.dbsession.query(Matakuliah)
            .filter(Matakuliah.kode_mk == kode_baru, Matakuliah.id != mk_id)
            .first()
        )
        if cek_kode is not None:
            request.response.status = 400
            return {'status': 'error', 'message': f"Kode mata kuliah '{kode_baru}' sudah digunakan."}
        mk.kode_mk = kode_baru

    if 'nama_mk' in payload:
        nama_baru = str(payload['nama_mk']).strip()
        if not nama_baru:
            request.response.status = 400
            return {'status': 'error', 'message': "Field 'nama_mk' tidak boleh kosong."}
        mk.nama_mk = nama_baru

    if 'sks' in payload:
        sks_baru, err_sks = _validasi_integer_positif(payload['sks'], 'sks')
        if err_sks:
            request.response.status = 400
            return {'status': 'error', 'message': err_sks}
        mk.sks = sks_baru

    if 'semester' in payload:
        sem_baru, err_sem = _validasi_integer_positif(payload['semester'], 'semester')
        if err_sem:
            request.response.status = 400
            return {'status': 'error', 'message': err_sem}
        mk.semester = sem_baru

    request.dbsession.flush()

    return {
        'status': 'success',
        'message': 'Data mata kuliah berhasil diperbarui.',
        'data': mk.to_dict(),
    }


@view_config(route_name='delete_matakuliah', renderer='json')
def delete_matakuliah(request):
    """DELETE /api/matakuliah/{id} -> Menghapus mata kuliah berdasarkan ID."""
    try:
        mk_id = int(request.matchdict['id'])
    except ValueError:
        request.response.status = 400
        return {'status': 'error', 'message': 'ID mata kuliah harus berupa angka.'}

    mk = request.dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if mk is None:
        request.response.status = 404
        return {'status': 'error', 'message': f'Matakuliah dengan ID {mk_id} tidak ditemukan.'}

    request.dbsession.delete(mk)
    request.dbsession.flush()

    return {
        'status': 'success',
        'message': f'Matakuliah dengan ID {mk_id} berhasil dihapus.',
    }