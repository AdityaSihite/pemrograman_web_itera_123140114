from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from katalog_api.models import Category, Product


class NotFoundError(Exception):
    pass


class ConflictError(Exception):
    pass


class CategoryService:
    def __init__(self, session: Session):
        self.session = session

    def list_categories(self):
        return self.session.query(Category).order_by(Category.id.asc()).all()

    def get_category(self, category_id: int) -> Category:
        category = self.session.query(Category).filter(Category.id == category_id).first()
        if not category:
            raise NotFoundError(f"Kategori dengan ID {category_id} tidak ditemukan.")
        return category

    def create_category(self, data: dict) -> Category:
        category = Category(
            name=data["name"].strip(),
            description=data.get("description"),
        )
        self.session.add(category)
        try:
            self.session.flush()
        except IntegrityError as exc:
            raise ConflictError("Nama kategori sudah digunakan.") from exc
        return category

    def update_category(self, category_id: int, data: dict) -> Category:
        category = self.get_category(category_id)
        if "name" in data:
            category.name = data["name"].strip()
        if "description" in data:
            category.description = data["description"]
        try:
            self.session.flush()
        except IntegrityError as exc:
            raise ConflictError("Nama kategori sudah digunakan.") from exc
        return category

    def delete_category(self, category_id: int) -> None:
        category = self.get_category(category_id)
        self.session.delete(category)
        self.session.flush()


class ProductService:
    def __init__(self, session: Session):
        self.session = session

    def list_products(self):
        return self.session.query(Product).order_by(Product.id.asc()).all()

    def get_product(self, product_id: int) -> Product:
        product = self.session.query(Product).filter(Product.id == product_id).first()
        if not product:
            raise NotFoundError(f"Produk dengan ID {product_id} tidak ditemukan.")
        return product

    def create_product(self, data: dict) -> Product:
        category = (
            self.session.query(Category)
            .filter(Category.id == data["category_id"])
            .first()
        )
        if not category:
            raise NotFoundError(f"Kategori dengan ID {data['category_id']} tidak ditemukan.")

        product = Product(
            category_id=data["category_id"],
            sku=data["sku"].strip(),
            name=data["name"].strip(),
            price=data["price"],
            stock=data["stock"],
        )
        self.session.add(product)
        try:
            self.session.flush()
        except IntegrityError as exc:
            raise ConflictError("SKU produk sudah terdaftar.") from exc
        return product

    def update_product(self, product_id: int, data: dict) -> Product:
        product = self.get_product(product_id)

        if "category_id" in data:
            category = (
                self.session.query(Category)
                .filter(Category.id == data["category_id"])
                .first()
            )
            if not category:
                raise NotFoundError(f"Kategori dengan ID {data['category_id']} tidak ditemukan.")
            product.category_id = data["category_id"]

        if "sku" in data:
            product.sku = data["sku"].strip()
        if "name" in data:
            product.name = data["name"].strip()
        if "price" in data:
            product.price = data["price"]
        if "stock" in data:
            product.stock = data["stock"]

        try:
            self.session.flush()
        except IntegrityError as exc:
            raise ConflictError("SKU produk sudah terdaftar.") from exc
        return product

    def delete_product(self, product_id: int) -> None:
        product = self.get_product(product_id)
        self.session.delete(product)
        self.session.flush()
