from pydantic import BaseModel

class DashboardRead(BaseModel):
    total: int
    nao_iniciado: int
    cursando: int
    concluido: int
    progresso_percentual: float
