from fastapi import FastAPI
from autos import router as autos_router
from database import engine, Base
from ventas import router as ventas_router

app = FastAPI()

def init_db():
    Base.metadata.create_all(engine)
    
init_db()

app.include_router(autos_router)
app.include_router(ventas_router)