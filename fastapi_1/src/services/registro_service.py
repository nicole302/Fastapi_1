from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from src.models.tipo_gasto_model import Registro
# FIXME: importar os schemas (TipoGastoCreate)
from src.schemas.schema import RegistroCreate

def create(db: Session, registro: RegistroCreate):
    db_registro = Registro(**registro.model_dump())
    db.add(db_registro)
    db.commit()
    db.refresh(db_registro)
    return db_registro