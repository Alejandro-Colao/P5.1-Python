from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database.database import get_db
from app.models import models
from app.schemas import schemas

router = APIRouter(
    prefix="/alumnos",
    tags=["Alumnos"]
)

@router.post("/", response_model=schemas.AlumnoResponse, status_code=status.HTTP_201_CREATED)
def create_alumno(alumno: schemas.AlumnoCreate, db: Session = Depends(get_db)):
    # Check if curso exists
    curso = db.query(models.Curso).filter(models.Curso.id == alumno.curso_id).first()
    if not curso:
        raise HTTPException(status_code=400, detail="El curso especificado no existe")
        
    # Check if email is already registered
    db_alumno = db.query(models.Alumno).filter(models.Alumno.email == alumno.email).first()
    if db_alumno:
        raise HTTPException(status_code=400, detail="Email ya registrado")
        
    db_alumno = models.Alumno(**alumno.model_dump())
    db.add(db_alumno)
    db.commit()
    db.refresh(db_alumno)
    return db_alumno

@router.get("/", response_model=List[schemas.AlumnoResponse])
def get_alumnos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    alumnos = db.query(models.Alumno).offset(skip).limit(limit).all()
    return alumnos

@router.get("/{alumno_id}", response_model=schemas.AlumnoResponse)
def get_alumno(alumno_id: int, db: Session = Depends(get_db)):
    alumno = db.query(models.Alumno).filter(models.Alumno.id == alumno_id).first()
    if alumno is None:
        raise HTTPException(status_code=404, detail="Alumno no encontrado")
    return alumno

@router.put("/{alumno_id}", response_model=schemas.AlumnoResponse)
def update_alumno(alumno_id: int, alumno: schemas.AlumnoUpdate, db: Session = Depends(get_db)):
    db_alumno = db.query(models.Alumno).filter(models.Alumno.id == alumno_id).first()
    if db_alumno is None:
        raise HTTPException(status_code=404, detail="Alumno no encontrado")
        
    update_data = alumno.model_dump(exclude_unset=True)
    
    # Validations if specific fields are being updated
    if 'curso_id' in update_data and update_data['curso_id'] is not None:
        curso = db.query(models.Curso).filter(models.Curso.id == update_data['curso_id']).first()
        if not curso:
            raise HTTPException(status_code=400, detail="El nuevo curso especificado no existe")
            
    if 'email' in update_data and update_data['email'] != db_alumno.email:
        existing_email = db.query(models.Alumno).filter(models.Alumno.email == update_data['email']).first()
        if existing_email:
            raise HTTPException(status_code=400, detail="Email ya registrado por otro alumno")

    for key, value in update_data.items():
        setattr(db_alumno, key, value)
        
    db.commit()
    db.refresh(db_alumno)
    return db_alumno

@router.delete("/{alumno_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_alumno(alumno_id: int, db: Session = Depends(get_db)):
    db_alumno = db.query(models.Alumno).filter(models.Alumno.id == alumno_id).first()
    if db_alumno is None:
        raise HTTPException(status_code=404, detail="Alumno no encontrado")
    
    db.delete(db_alumno)
    db.commit()
    return None
