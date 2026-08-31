from pydantic import BaseModel
from typing import List


class ReporteTiempo(BaseModel):
    documento: str
    horas_trabajadas: int
    tipo_contrato: str  # Debe ser "FIJO" o "PRESTACION"


class PeticionNomina(BaseModel):
    mes_liquidacion: str
    trabajadores: List[ReporteTiempo]