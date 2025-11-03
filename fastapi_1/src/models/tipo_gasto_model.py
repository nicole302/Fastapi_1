from sqlalchemy import Integer, Column, String
from sqlalchemy.orm import relationship


class TipoGasto():
    __tablename__ = 'TipoGasto'

    id - Column(Integer, primary_key=True, autoincrement=True)
    descricao = Column(String(50), nullable=False, unique=True)

    registros = relationship("Registro", back_populates='TipoGasto', cascade='all, delete-orphan')