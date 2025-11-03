from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class RegistroBase(BaseModel):
    vlr_gasto: float
    observacao: Optional[str] = None
    fk_tipo_gasto: int

class RegistroCreate(RegistroBase):
    pass
class RegistroResponse(RegistroBase):
    id: int
    dt_hr_gasto: datetime

class TipoGastoBase(BaseModel):
    descriçao: str

class     
        
