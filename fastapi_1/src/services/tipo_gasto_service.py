from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from src.models.tipo_gasto_model import TipoGasto
# FIXME: importar os schemas (TipoGastoCreate)
from src.schemas.schema import TipoGastoCreate


def create(db: Session, tipo_gasto: TipoGastoCreate): 
    db_tipo = TipoGasto(descricao=tipo_gasto.descricao)
    db.add(db_tipo)
    db.commit()
    db.refresh(db_tipo)
    return db_tipo

def lista_tipo_gasto(db: Session):
    return db.query(TipoGasto).all()