from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.database import engine
from app.models import models
from app.routes import cursos, alumnos

# Create db tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Alumnos y Cursos",
    description="API REST para la gestión de alumnos y cursos con FastAPI y SQLAlchemy",
    version="1.0.0",
    root_path="",
)

# Configuración de CORS
origins = [
    "http://localhost",
    "http://localhost:8000",
    "http://localhost:3000",
    "http://127.0.0.1:8000",
    "http://127.0.0.1:3000"
    # Puedes añadir más dominios o "*" para permitir todos durante desarrollo
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Permitir todos los orígenes para facilitar el desarrollo frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(cursos.router)
app.include_router(alumnos.router)

@app.get("/")
def read_root():
    return {
        "message": "Bienvenido a la API de Alumnos y Cursos",
        "docs_url": "/docs"
    }
