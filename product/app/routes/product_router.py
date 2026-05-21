from typing import Optional, List

from fastapi import (
    APIRouter,
    HTTPException,
    UploadFile,
    File
)

from pydantic import BaseModel

from app.domain.product_domain import Product

from app.services.product_service import (
    create_product,
    get_all_products,
    get_product_by_id,
    search_products,
    update_product,
    delete_product
)

from app.utils.image_helper import save_compressed_image


router = APIRouter(
    prefix="/api/products",
    tags=["Products"]
)


# ---------------- DTO ----------------

class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    sku: Optional[str] = None

    category_id: Optional[str] = None
    subcategory_id: Optional[str] = None

    images: Optional[List[str]] = []

    stock: int = 0

    is_active: bool = True


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    sku: Optional[str] = None

    stock: Optional[int] = None

    is_active: Optional[bool] = None

    images: Optional[List[str]] = None


# ---------------- IMAGE UPLOAD ----------------

@router.post("/upload")
async def upload_image(
    file: UploadFile = File(...)
):

    image_url = await save_compressed_image(file)

    return {
        "status": "success",
        "image_url": image_url
    }


# ---------------- CREATE ----------------

@router.post("")
async def create(payload: ProductCreate):

    product = Product(**payload.model_dump())

    data = await create_product(product)

    return {
        "status": "success",
        "data": data
    }


# ---------------- LIST ----------------

@router.get("")
async def list_all():

    data = await get_all_products()

    return {
        "status": "success",
        "items": data
    }


# ---------------- SEARCH ----------------

@router.get("/search")
async def search(
    q: str = "",
    page: int = 1,
    limit: int = 10
):

    return await search_products(
        q=q,
        page=page,
        limit=limit
    )


# ---------------- DETAIL ----------------

@router.get("/{id}")
async def detail(id: str):

    data = await get_product_by_id(id)

    if not data:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "status": "success",
        "data": data
    }


# ---------------- UPDATE ----------------

@router.put("/{id}")
async def update(
    id: str,
    payload: ProductUpdate
):

    updates = payload.model_dump(
        exclude_unset=True
    )

    if not updates:
        raise HTTPException(
            status_code=400,
            detail="No fields to update"
        )

    data = await update_product(
        id,
        updates
    )

    if not data:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "status": "success",
        "data": data
    }


# ---------------- DELETE ----------------

@router.delete("/{id}")
async def delete(id: str):

    data = await delete_product(id)

    if not data:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "status": "success",
        "deleted_id": id
    }