from marshmallow import Schema, fields, validate


class CategoryCreateSchema(Schema):
    name = fields.Str(required=True, validate=validate.Length(min=2, max=100))
    description = fields.Str(allow_none=True)


class CategoryUpdateSchema(Schema):
    name = fields.Str(validate=validate.Length(min=2, max=100))
    description = fields.Str(allow_none=True)


class CategoryResponseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    description = fields.Str(allow_none=True)


class ProductCreateSchema(Schema):
    category_id = fields.Int(required=True, validate=validate.Range(min=1))
    sku = fields.Str(required=True, validate=validate.Length(min=2, max=50))
    name = fields.Str(required=True, validate=validate.Length(min=2, max=150))
    price = fields.Decimal(required=True, as_string=False, validate=validate.Range(min=0))
    stock = fields.Int(required=True, validate=validate.Range(min=0))


class ProductUpdateSchema(Schema):
    category_id = fields.Int(validate=validate.Range(min=1))
    sku = fields.Str(validate=validate.Length(min=2, max=50))
    name = fields.Str(validate=validate.Length(min=2, max=150))
    price = fields.Decimal(as_string=False, validate=validate.Range(min=0))
    stock = fields.Int(validate=validate.Range(min=0))


class ProductResponseSchema(Schema):
    id = fields.Int(dump_only=True)
    category_id = fields.Int(required=True)
    sku = fields.Str(required=True)
    name = fields.Str(required=True)
    price = fields.Float(required=True)
    stock = fields.Int(required=True)
