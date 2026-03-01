from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database.database import get_db
from app.models import models
from app.schemas import schemas

router = APIRouter(
    prefix="/cursos",
    tags=["Cursos"]
)

@router.post("/", response_model=schemas.CursoResponse, status_code=status.HTTP_201_CREATED)
def create_curso(curso: schemas.CursoCreate, db: Session = Depends(get_db)):
    db_curso = models.Curso(**curso.model_dump())
    db.add(db_curso)
    db.commit()
    db.refresh(db_curso)
    return db_curso

@router.get("/", response_model=List[schemas.CursoResponse])
def get_cursos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    cursos = db.query(models.Curso).offset(skip).limit(limit).all()
    return cursos

@router.get("/{curso_id}", response_model=schemas.CursoResponse)
def get_curso(curso_id: int, db: Session = Depends(get_db)):
    curso = db.query(models.Curso).filter(models.Curso.id == curso_id).first()
    if curso is None:
        raise HTTPException(status_code=404, detail="Curso no encontrado")
    return curso

@router.put("/{curso_id}", response_model=schemas.CursoResponse)
def update_curso(curso_id: int, curso: schemas.CursoUpdate, db: Session = Depends(get_db)):
    db_curso = db.query(models.Curso).filter(models.Curso.id == curso_id).first()
    if db_curso is None:
        raise HTTPException(status_code=404, detail="Curso no encontrado")
    
    update_data = curso.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_curso, key, value)
        
    db.commit()
    db.refresh(db_curso)
    return db_curso

@router.delete("/{curso_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_curso(curso_id: int, db: Session = Depends(get_db)):
    db_curso = db.query(models.Curso).filter(models.Curso.id == curso_id).first()
    if db_curso is None:
        raise HTTPException(status_code=404, detail="Curso no encontrado")
    
    db.delete(db_curso)
    db.commit()
    return None
