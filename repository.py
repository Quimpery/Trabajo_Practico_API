from fastapi import HTTPException
from sqlalchemy.orm import Session
from models import Auto, AutoCreate, AutoUpdate, Venta, VentaCreate, VentaUpdate
from typing import List, Optional

class IAutoRepository():
   
    def create(auto: AutoCreate, db:Session) -> Auto:
        pass
    
    def get_by_id(auto_id: int, db:Session) -> Optional[Auto]:
        pass
    
    def get_all(skip: int, limit: int, db:Session) -> List[Auto]:
        pass
    
    def update(auto_id: int, auto_update: AutoUpdate, db:Session) -> Optional[Auto]:
        pass
    
    def delete(auto_id: int, db:Session) -> bool:
        pass
    
    def get_by_chasis(numero_chasis: str, db:Session) -> Optional[Auto]:
        pass


class IVentaRepository():
    def create(venta: VentaCreate, db:Session) -> Venta:
        pass
    
    def get_by_id(venta_id: int, db:Session) -> Optional[Venta]:
        pass
    
    def get_all(skip: int, limit: int, db:Session) -> List[Venta]:
        pass
    
    def update(venta_id: int, venta_update: VentaUpdate, db:Session) -> Optional[Venta]:
        pass 
    
    def delete(venta_id: int, db:Session) -> bool:
        pass
    
    def get_by_auto_id(auto_id: int, db:Session) -> List[Venta]:
        pass
   
    def get_by_comprador(nombre: str, db:Session) -> List[Venta]:
        pass

class AutoRepository(IAutoRepository):
    def create(self, auto:AutoCreate, db:Session) ->Auto:
        auto_unico = db.query(Auto).filter(Auto.numero_chasis == auto.numero_chasis).first()
        
        if auto_unico:
            raise HTTPException(
                status_code = 400,
                detail = "El numero ingreado ya existe"
            )
        db_auto = Auto(marca = auto.marca, modelo = auto.modelo, anio= auto.anio, numero_chasis= auto.numero_chasis)
        db.add(db_auto)
        db.commit()
        db.refresh(db_auto)
        return db_auto
    
    def get_by_id(self,auto_id: int, db:Session) ->Optional[Auto]:
        return db.query(Auto).filter(Auto.id == auto_id).first()
    
    def get_all(self,skip, limit, db):
        return db.query(Auto).all
    
    def update(self,auto_id, auto_update, db):
        db_auto = Auto(db.query(Auto).filter(Auto.id == auto_id).first())
        if(db_auto!=None):
            db_auto.marca = auto_update.marca
            db_auto.anio = auto_update.anio
            db_auto.modelo = auto_update.modelo
            db_auto.numero_chasis = auto_update.numero_chasis
            db.add(db_auto)
            db.commit()
            db.refresh(db_auto)
            return db_auto
    
    def delete(self,auto_id, db):
        db_auto = Auto(db.query(Auto).filter(Auto.id == auto_id).first())
        if(db_auto!=None):
            db.delete(db_auto)
            db.commit()
            db.refresh()
    
    def get_by_chasis(numero_chasis, db):
        
        return db.query(Auto).filter(Auto.numero_chasis==numero_chasis).first()
    
class VentaRepository(IVentaRepository):
    def create(self,venta: VentaCreate, db:Session) -> Venta:
        db_venta = Venta(nombre_comprador = venta.nombre_comprador, precio = venta.precio, auto_id = venta.auto_id, fecha_venta = venta.fecha_venta)
        db.add(db_venta)
        db.commit()
        db.refresh(db_venta)
        return db_venta
    
    def get_by_id(self,venta_id: int, db:Session) -> Optional[Venta]:
        return db.query(Venta).filter(Venta.id== venta_id).first()
    
    def get_all(self,skip: int, limit: int, db:Session) -> List[Venta]:
        return db.query(Venta).all()
    
    def update(self,venta_id: int, venta_update: VentaUpdate, db:Session) -> Optional[Venta]:
        db_venta = Venta(db.query(Venta).filter(Venta.id == venta_id).first())
        if(db_venta !=None):
            db_venta.nombre_comprador= venta_update.nombre_comprador
            db_venta.precio = venta_update.precio
            db_venta.fecha_venta = venta_update.fecha_venta
            db.add(db_venta)
            db.commit()
            db.refresh(db_venta)
    
    def delete( self,venta_id: int, db: Session):
        db_venta = Venta(db.query(Venta).filter(Venta.id== venta_id).first())
        if(db_venta !=None):
            db.delete(db_venta)
            db.commit()
            db.refresh()
    
    def get_by_comprador(self,nombre: str, db: Session):
        return db.query(Venta).filter(Venta.nombre_comprador == nombre).first()
    
    

    
    
        
