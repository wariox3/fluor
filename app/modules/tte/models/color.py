from sqlalchemy import Column, String
from app.core.tenant_database import Base


class Color(Base):
    __tablename__ = "tte_color"

    codigo_color_pk = Column(String(20), primary_key=True, index=True)
    nombre = Column(String(100), nullable=True)
