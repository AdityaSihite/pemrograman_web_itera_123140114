import sqlalchemy as sa
from sqlalchemy.orm import sessionmaker
import zope.sqlalchemy

from .meta import Base  # noqa: F401
from .mahasiswa import Mahasiswa  # noqa: F401
from .matakuliah import Matakuliah  # noqa: F401


def get_engine(settings, prefix='sqlalchemy.'):
    return sa.engine_from_config(settings, prefix)


def get_session_factory(engine):
    factory = sessionmaker()
    factory.configure(bind=engine)
    return factory


def get_tm_session(session_factory, transaction_manager, request=None):
    dbsession = session_factory()
    zope.sqlalchemy.register(
        dbsession, transaction_manager=transaction_manager
    )
    if request is not None:
        request.dbsession_factory = session_factory

        def cleanup(request):
            dbsession.close()

        request.add_finished_callback(cleanup)
    return dbsession


def includeme(config):
    settings = config.get_settings()
    settings['tm.manager_hook'] = 'pyramid_tm.explicit_manager'
    config.include('pyramid_tm')

    session_factory = get_session_factory(get_engine(settings))
    config.registry['dbsession_factory'] = session_factory

    config.add_request_method(
        lambda r: get_tm_session(session_factory, r.tm, r),
        'dbsession',
        reify=True,
    )