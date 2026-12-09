def test_categories_crud_and_validation(db_testapp):
    app, cat_id, _ = db_testapp

    res = app.get("/api/categories", status=200)
    assert res.json["status"] == "success"
    assert len(res.json["data"]) >= 1

    created = app.post_json(
        "/api/categories",
        {"name": "Aksesoris", "description": "Perlengkapan tambahan"},
        status=201,
    )
    new_cat_id = created.json["data"]["id"]
    assert created.json["data"]["name"] == "Aksesoris"

    detail = app.get(f"/api/categories/{new_cat_id}", status=200)
    assert detail.json["data"]["id"] == new_cat_id

    updated = app.put_json(
        f"/api/categories/{new_cat_id}",
        {"description": "Deskripsi diperbarui"},
        status=200,
    )
    assert updated.json["data"]["description"] == "Deskripsi diperbarui"

    app.delete(f"/api/categories/{new_cat_id}", status=200)
    app.get(f"/api/categories/{new_cat_id}", status=404)
    app.post_json("/api/categories", {"name": "A"}, status=400)


def test_products_crud_and_foreign_key_validation(db_testapp):
    app, cat_id, prod_id = db_testapp

    res = app.get("/api/products", status=200)
    assert any(item["id"] == prod_id for item in res.json["data"])

    created = app.post_json(
        "/api/products",
        {
            "category_id": cat_id,
            "sku": "AT-002",
            "name": "Buku Catatan",
            "price": 15000,
            "stock": 10,
        },
        status=201,
    )
    new_prod_id = created.json["data"]["id"]
    assert created.json["data"]["sku"] == "AT-002"

    app.put_json(f"/api/products/{new_prod_id}", {"stock": 25}, status=200)
    app.delete(f"/api/products/{new_prod_id}", status=200)
    app.get(f"/api/products/{new_prod_id}", status=404)

    app.post_json(
        "/api/products",
        {
            "category_id": 9999,
            "sku": "AT-999",
            "name": "Produk Invalid",
            "price": 10000,
            "stock": 5,
        },
        status=404,
    )

    app.post_json(
        "/api/products",
        {
            "category_id": cat_id,
            "sku": "AT-NEG",
            "name": "Harga Minus",
            "price": -500,
            "stock": 5,
        },
        status=400,
    )
