from fastapi import APIRouter, Depends
from models import AutoCreate, AutoResponseWithVentas
from repository import AutoRepository, VentaRepository
from database import get_db
from sqlalchemy.orm import Session

router= APIRouter()
repo = AutoRepository()

@router.post("/autos")
def crear_auto(auto:AutoCreate, db:Session = Depends(get_db)):
    return repo.create(auto,db)

@router.get("/autos")
def obtener_autos(skip : int, limit : int,db:Session = Depends(get_db)):
    return repo.get_all(skip, limit, db)

@router.get("/autos/chasis/{numero_chasis}")
def obtener_auto_chasis(numero_chasis : str, db:Session = Depends(get_db)):
    return repo.get_by_chasis(numero_chasis, db)

@router.get("/autos/{auto_id}")
def obtener_auto_id(auto_id : int, db:Session = Depends(get_db)):
    return repo.get_by_id(auto_id , db)

@router.put("/autos/{auto_id}")
def Actualizar_auto(auto_id : int, autoUpdate: int, db:Session = Depends(get_db)):
    return repo.update(auto_id, autoUpdate, db)


@router.delete("/autos/{auto_id}")
def Eliminar_auto(auto_id : int, db:Session = Depends(get_db)):
    return repo.delete(auto_id,db)



@router.get("/autos/{auto_id}/with-ventas", response_model = AutoResponseWithVentas)
def auto_con_venta(auto_id:int , db:Session = Depends(get_db)):
    datos_auto = repo.get_by_id(auto_id, db) 
    auto_data = datos_auto
    return auto_data 
    