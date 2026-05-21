CREATE EXTENSION IF NOT EXISTS "pgcrypto";

CREATE TABLE IF NOT EXISTS products (

    id UUID PRIMARY KEY,

    name TEXT NOT NULL,

    description TEXT,

    price NUMERIC(10,2) NOT NULL DEFAULT 0,

    sku TEXT UNIQUE,

    category_id UUID,

    subcategory_id UUID,

    images JSONB DEFAULT '[]'::jsonb,

    reviews JSONB DEFAULT '[]'::jsonb,

    stock INTEGER DEFAULT 0,

    is_active BOOLEAN DEFAULT TRUE,

    is_deleted BOOLEAN DEFAULT FALSE,

    created_at TIMESTAMP DEFAULT NOW(),

    updated_at TIMESTAMP DEFAULT NOW()
);