from sqlalchemy import Column, Integer, String
from config.database import Base

class NoConformidad(Base):
    __tablename__ = "no_conformidades"

    id = Column(Integer, primary_key=True)
    proceso = Column(String)
    descripcion = Column(String)
    causa = Column(String)
    accion_correctiva = Column(String)
    estado = Column(String)