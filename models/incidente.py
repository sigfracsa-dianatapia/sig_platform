from sqlalchemy import Column, Integer, String, Date
from config.database import Base

class Incidente(Base):
    __tablename__ = "incidentes"

    id = Column(Integer, primary_key=True)
    tipo = Column(String)
    fecha = Column(Date)
    descripcion = Column(String)
    severidad = Column(String)