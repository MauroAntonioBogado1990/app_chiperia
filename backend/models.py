# models.py
from sqlmodel import SQLModel, Field

class Chipa(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nombre: str
    variante: str
    precio_base: float
    margen: float = 0.3  # 30% por defecto
    disponible: bool = True
    ingredientes: str | None = Field(default=None, description="Ingredientes de la chipá")

    def precio_final(self) -> float:
        return round(self.precio_base * (1 + self.margen), 2)
