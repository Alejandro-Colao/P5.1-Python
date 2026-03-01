from pydantic import BaseModel, ConfigDict
from typing import Optional

# Alumno Schemas
class AlumnoBase(BaseModel):
    nombre: str
    email: str
    edad: int
    graduado: Optional[bool] = False

class AlumnoCreate(AlumnoBase):
    curso_id: int

class AlumnoUpdate(BaseModel):
    nombre: Optional[str] = None
    email: Optional[str] = None
    edad: Optional[int] = None
    graduado: Optional[bool] = None
    curso_id: Optional[int] = None

class AlumnoResponse(AlumnoBase):
    id: int
    curso_id: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)

# Curso Schemas
class CursoBase(BaseModel):
    titulo: str
    descripcion: str
    creditos: int
    horas: int
    activo: Optional[bool] = True

class CursoCreate(CursoBase):
    pass

class CursoUpdate(BaseModel):
    titulo: Optional[str] = None
    descripcion: Optional[str] = None
    creditos: Optional[int] = None
    horas: Optional[int] = None
    activo: Optional[bool] = None

class CursoResponse(CursoBase):
    id: int
    alumnos: list[AlumnoResponse] = []

    model_config = ConfigDict(from_attributes=True)
