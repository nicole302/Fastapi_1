from sqlalchemy import Column, Integer, DateTime, ForeignKey, Text, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from src.connection import Base

class Registro(Base):
    __tablename__ = 'Regsitro'


    id = Column(Integer, primary_key=True, autoincrement=True)
    dt_hr_gasto = Column(DateTime, default=datetime.now())
    vir_gasto = Column(Float, nullable=False)
    observacao = Column (Text)

    fk_tipo_gasto = Column(Integer, ForeignKey('tipo_gasto.id'))
    tipo_gasto = relationship("TipoGasto", back_populates='Registros')
