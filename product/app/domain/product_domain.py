import uuid
from datetime import datetime
from typing import Optional, List


class Product:

    def __init__(
        self,
        name: str,
        description: Optional[str] = None,
        price: float = 0.0,
        sku: Optional[str] = None,
        category_id: Optional[str] = None,
        subcategory_id: Optional[str] = None,
        images: Optional[List[str]] = None,
        stock: int = 0,
        is_active: bool = True,
        is_deleted: bool = False,
        id: Optional[str] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None
    ):

        self.id = id or str(uuid.uuid4())
        self.name = name
        self.description = description
        self.price = price
        self.sku = sku

        self.category_id = category_id
        self.subcategory_id = subcategory_id

        self.images = images or []
        self.stock = stock

        self.is_active = is_active
        self.is_deleted = is_deleted

        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()

    def touch(self):
        self.updated_at = datetime.utcnow()

    def activate(self):
        self.is_active = True
        self.touch()

    def deactivate(self):
        self.is_active = False
        self.touch()

    def soft_delete(self):
        self.is_deleted = True
        self.touch()

    def restore(self):
        self.is_deleted = False
        self.touch()

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "price": self.price,
            "sku": self.sku,
            "category_id": self.category_id,
            "subcategory_id": self.subcategory_id,
            "images": self.images,
            "stock": self.stock,
            "is_active": self.is_active,
            "is_deleted": self.is_deleted,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }