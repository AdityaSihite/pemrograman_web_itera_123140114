import json
from marshmallow import ValidationError
from pyramid.response import Response
from pyramid.view import view_config

from katalog_api.schemas import (
    CategoryCreateSchema,
    CategoryResponseSchema,
    CategoryUpdateSchema,
)
from katalog_api.services import CategoryService, ConflictError, NotFoundError

create_schema = CategoryCreateSchema()
update_schema = CategoryUpdateSchema()
item_schema = CategoryResponseSchema()
list_schema = CategoryResponseSchema(many=True)


def _json_response(payload: dict, status: int = 200) -> Response:
    return Response(
        body=json.dumps(payload),
        status=status,
        content_type="application/json",
        charset="utf-8",
    )


def _parse_id(request):
    try:
        return int(request.matchdict["id"])
    except (KeyError, ValueError):
        return None


@view_config(route_name="categories_list_create", request_method="GET")
def list_categories(request):
    service = CategoryService(request.db_session)
    items = service.list_categories()
    return _json_response({"status": "success", "data": list_schema.dump(items)}, 200)


@view_config(route_name="categories_list_create", request_method="POST")
def create_category(request):
    try:
        body = request.json_body
    except Exception:
        return _json_response({"status": "error", "message": "Body JSON tidak valid."}, 400)

    try:
        valid_data = create_schema.load(body)
    except ValidationError as err:
        return _json_response({"status": "error", "errors": err.messages}, 400)

    service = CategoryService(request.db_session)
    try:
        created = service.create_category(valid_data)
    except ConflictError as err:
        return _json_response({"status": "error", "message": str(err)}, 400)

    return _json_response(
        {
            "status": "success",
            "message": "Kategori berhasil ditambahkan.",
            "data": item_schema.dump(created),
        },
        201,
    )


@view_config(route_name="category_detail", request_method="GET")
def get_category(request):
    category_id = _parse_id(request)
    if category_id is None:
        return _json_response({"status": "error", "message": "ID kategori tidak valid."}, 400)

    service = CategoryService(request.db_session)
    try:
        item = service.get_category(category_id)
    except NotFoundError as err:
        return _json_response({"status": "error", "message": str(err)}, 404)

    return _json_response({"status": "success", "data": item_schema.dump(item)}, 200)


@view_config(route_name="category_detail", request_method="PUT")
def update_category(request):
    category_id = _parse_id(request)
    if category_id is None:
        return _json_response({"status": "error", "message": "ID kategori tidak valid."}, 400)

    try:
        body = request.json_body
    except Exception:
        return _json_response({"status": "error", "message": "Body JSON tidak valid."}, 400)

    try:
        valid_data = update_schema.load(body)
    except ValidationError as err:
        return _json_response({"status": "error", "errors": err.messages}, 400)

    service = CategoryService(request.db_session)
    try:
        updated = service.update_category(category_id, valid_data)
    except NotFoundError as err:
        return _json_response({"status": "error", "message": str(err)}, 404)
    except ConflictError as err:
        return _json_response({"status": "error", "message": str(err)}, 400)

    return _json_response(
        {
            "status": "success",
            "message": "Kategori berhasil diperbarui.",
            "data": item_schema.dump(updated),
        },
        200,
    )


@view_config(route_name="category_detail", request_method="DELETE")
def delete_category(request):
    category_id = _parse_id(request)
    if category_id is None:
        return _json_response({"status": "error", "message": "ID kategori tidak valid."}, 400)

    service = CategoryService(request.db_session)
    try:
        service.delete_category(category_id)
    except NotFoundError as err:
        return _json_response({"status": "error", "message": str(err)}, 404)

    return _json_response({"status": "success", "message": "Kategori berhasil dihapus."}, 200)
