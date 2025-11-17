import re
from typing import Optional
from pydantic import BaseModel, Field, validator
import datetime
from sqlalchemy import Column, Date, ForeignKey, Integer, String, Float, DateTime
from sqlalchemy.orm import relationship
from database import Base

class Auto(Base):
    __tablename__="autos"

    id = Column(Integer, primary_key=True, index=True)
    marca = Column(String, nullable=False)
    modelo = Column(String, nullable=False)
    anio = Column(Integer, nullable=False)
    numero_chasis = Column(String, nullable=False)
    ventas = relationship("Venta", back_populates="auto")


class AutoBase(BaseModel):
    marca : str
    modelo : str
    anio : int = Field(..., gt=1900, le=datetime.datetime.now().year)
    numero_chasis : str 
    
    @validator("numero_chasis")
    def numero_chasis_unico(cls,v):
     if not re.match( r"^[a-zA-Z0-9]+$", v):
        raise ValueError("El dato ingresado no es de tipo alfanumerico")
     return v
    

class AutoCreate(AutoBase):
    pass

class AutoUpdate(AutoBase):
    marca : Optional[str]
    modelo : Optional[str]
    anio : Optional[int] = Field(..., gt=1900, le=datetime.datetime.now().year)
    numero_chasis : Optional[str]

class AutoResponse(AutoBase):
    id : int

    class Config:
        from_attributes = True

class AutoResponseWithVentas(AutoResponse):
    ventas :list["VentaResponse"] = [] 
     




class Venta(Base):
    __tablename__="ventas"

    id = Column(Integer,primary_key = True, index=True)
    nombre_comprador = Column(String, nullable = False)
    precio = Column(Float, nullable = False)
    auto_id = Column(Integer, ForeignKey("autos.id"))
    fecha_venta = Column(DateTime, nullable = False)
    auto=relationship("Auto", back_populates="ventas")

class VentaBase(BaseModel):
        nombre_comprador : str
        precio : float = Field(..., gt=0)
        auto_id : int
        fecha_venta : datetime.datetime
        
        @validator("nombre_comprador")
        def nombre_vacio(cls,v):
            if v == None:
                raise ValueError("El campo no puede estar vacio")
            return v
        
        @validator("fecha_venta")
        def validar_fecha(cls,v):
            if v.replace(tzinfo=None) > datetime.datetime.now():
                raise ValueError("Tiempo ingreado no valido")
            return v
    

class VentaCreate(VentaBase):
  pass

class VentaUpdate(VentaBase):
    nombre_comprador : Optional[str]
    precio : Optional[float]
    fecha_venta : Optional[datetime.datetime]


class VentaResponse(VentaBase):
    id : int
    class Config:
        from_attributes = True

class VentaResponseWithAuto(VentaResponse):
     auto : "AutoResponse" = None
        
