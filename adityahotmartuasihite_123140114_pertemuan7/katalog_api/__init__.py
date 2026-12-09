from pyramid.config import Configurator
from pyramid.events import NewRequest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


def add_cors_headers_callback(event):
    def _set_headers(request, response):
        response.headers.update({
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type, Authorization",
        })

    event.request.add_response_callback(_set_headers)


def main(global_config, **settings):
    engine = create_engine(settings["sqlalchemy.url"], future=True)
    SessionFactory = sessionmaker(bind=engine, autoflush=False, autocommit=False)

    config = Configurator(settings=settings)
    config.add_subscriber(add_cors_headers_callback, NewRequest)

    def get_db_session(request):
        session = SessionFactory()

        def cleanup(req):
            try:
                if req.exception is not None:
                    session.rollback()
                else:
                    session.commit()
            finally:
                session.close()

        request.add_finished_callback(cleanup)
        return session

    config.add_request_method(get_db_session, name="db_session", reify=True)
    config.include(".routes")
    config.scan(".views")
    return config.make_wsgi_app()
