from typing import Optional

from pydantic import BaseModel


class ColorResponse(BaseModel):
    codigo_color_pk: str
    nombre: Optional[str]

    model_config = {"from_attributes": True}


class ColorListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[ColorResponse]
