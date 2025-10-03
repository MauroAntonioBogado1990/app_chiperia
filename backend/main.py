# main.py
from fastapi import FastAPI
from sqlmodel import Session, SQLModel, create_engine, select
from models import Chipa

app = FastAPI()
engine = create_engine("sqlite:///chipas.db")

@app.on_event("startup")
def startup():
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        # Verifica si ya hay chipás cargadas
        if not session.exec(select(Chipa)).first():
            chipas_demo = [
                Chipa(nombre="Chipá Clásica", variante="Tradicional", precio_base=2000, margen=0.3),
                Chipa(nombre="Chipá con Salame", variante="Regional", precio_base=2200, margen=0.35),
                Chipa(nombre="Chipá con Queso", variante="Especial", precio_base=2200, margen=0.25),
            ]
            for chipa in chipas_demo:
                session.add(chipa)
            session.commit()

@app.get("/chipas/")
def listar_chipas():
    with Session(engine) as session:
        chipas = session.exec(select(Chipa)).all()
        return chipas