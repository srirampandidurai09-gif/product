import json

from app.domain.product_domain import Product

from app.utils.query_loader import load_queries

from app.core.database import (
    execute,
    query,
    query_all
)

queries = load_queries()


# ---------------- CREATE ----------------

async def create_product(product: Product):

    params = [
        product.id,
        product.name,
        product.description,
        product.price,
        product.sku,

        product.category_id,
        product.subcategory_id,

        json.dumps(product.images),

        product.stock,

        product.is_active,

        product.created_at,
        product.updated_at
    ]

    created = await execute(
        queries["product"]["create"],
        params,
        fetch_row=True
    )

    return created


# ---------------- GET ALL ----------------

async def get_all_products():

    return await query_all(
        queries["product"]["get_all"]
    )


# ---------------- GET BY ID ----------------

async def get_product_by_id(id: str):

    return await query(
        queries["product"]["get_by_id"],
        [id]
    )


# ---------------- SEARCH ----------------

async def search_products(
    q: str,
    page: int = 1,
    limit: int = 10
):

    offset = (page - 1) * limit

    items = await query_all(
        queries["product"]["search"],
        [q, limit, offset]
    )

    total = await query(
        queries["product"]["count_search"],
        [q]
    )

    return {
        "items": items,
        "total": total["total"],
        "page": page,
        "limit": limit
    }


# ---------------- UPDATE ----------------

async def update_product(
    id: str,
    updates: dict
):

    existing = await get_product_by_id(id)

    if not existing:
        return None

    fields = []
    values = []

    index = 2

    for key, value in updates.items():

        # JSONB handling
        if key == "images":
            value = json.dumps(value)

        fields.append(
            f"{key} = ${index}"
        )

        values.append(value)

        index += 1

    set_clause = ", ".join(fields)

    sql = f"""
    UPDATE products
    SET {set_clause},
        updated_at = NOW()
    WHERE id = $1
    RETURNING *;
    """

    updated = await execute(
        sql,
        [id] + values,
        fetch_row=True
    )

    return updated


# ---------------- DELETE ----------------

async def delete_product(id: str):

    existing = await get_product_by_id(id)

    if not existing:
        return None

    deleted = await execute(
        queries["product"]["delete"],
        [id],
        fetch_row=True
    )

    return deleted