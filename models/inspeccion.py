from sqlalchemy import Column, Integer, String, Date
from config.database import Base

class Inspeccion(Base):
    __tablename__ = "inspecciones"

    id = Column(Integer, primary_key=True)
    unidad = Column(String)
    conductor = Column(String)
    fecha = Column(Date)
    frenos = Column(String)
    luces = Column(String)
    observaciones = Column(String)