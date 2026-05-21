import os
import uuid

from PIL import Image

from fastapi import UploadFile


MEDIA_ROOT = "media/products"


async def save_compressed_image(
    file: UploadFile
):

    os.makedirs(
        MEDIA_ROOT,
        exist_ok=True
    )

    filename = f"{uuid.uuid4()}.jpg"

    file_path = os.path.join(
        MEDIA_ROOT,
        filename
    )

    temp_path = os.path.join(
        MEDIA_ROOT,
        f"temp_{filename}"
    )

    contents = await file.read()

    with open(temp_path, "wb") as f:
        f.write(contents)

    image = Image.open(temp_path)

    if image.mode in ("RGBA", "P"):
        image = image.convert("RGB")

    image.save(
        file_path,
        "JPEG",
        optimize=True,
        quality=70
    )

    os.remove(temp_path)

    return f"/media/products/{filename}"