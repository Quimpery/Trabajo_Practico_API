from fastapi import APIRouter, Depends
from models import VentaCreate, VentaResponseWithAuto
from repository import VentaRepository, AutoRepository
from database import get_db
from sqlalchemy.orm import Session

router= APIRouter()
repo = VentaRepository()

@router.post("/ventas")
def venta_nueva(venta:VentaCreate, db : Session = Depends(get_db)):
    return repo.create(venta,db)

@router.get("/ventas")
def obtener_venta(venta_id : int, db : Session = Depends(get_db)):
    return repo.get_all(venta_id,db)

@router.get("/ventas/{venta_id}")
def obtener_venta_por_id(venta_id: int, db : Session = Depends(get_db)):
    return repo.get_by_id(venta_id,db)

@router.put("/ventas/{venta_id}")
def actualizar_venta(venta_id: int, venta_update : int, db : Session = Depends(get_db)):
    return repo.update(venta_id, venta_update, db)

@router.delete("/ventas/{venta_id}")
def eliminar_venta(venta_id: int, db : Session = Depends(get_db)):
    return repo.delete(venta_id, db)

@router.get("/ventas/auto/{auto_id}")
def venta_especifica(auto_id : int,db : Session = Depends(get_db)):
    return repo.get_by_id(auto_id,db)

@router.get("/ventas/{venta_id}/with-auto",response_model = VentaResponseWithAuto)
def venta_con_comprador( venta_id : int, db : Session = Depends(get_db)):
    venta_auto = repo.get_by_id(venta_id,db)
    venta_data = venta_auto
    return venta_data


 
  


