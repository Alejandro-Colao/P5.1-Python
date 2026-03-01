# API Alumnos y Cursos

Esta es una API RESTful desarrollada con **FastAPI** y **SQLAlchemy**, que permite gestionar alumnos y cursos. Para el almacenamiento de datos, utiliza **PostgreSQL**.

La aplicación ha sido contenerizada con **Docker** y configurada con **Docker Compose** para facilitar su despliegue tanto en entornos locales como en servicios en la nube (como Render).

## Requisitos Previos

- [Docker](https://www.docker.com/) y [Docker Compose](https://docs.docker.com/compose/) instalados en tu sistema local.

## Ejecución Local

Para ejecutar la aplicación localmente, utilizamos Docker Compose, que se encargará de levantar el contenedor de la API y el contenedor de la base de datos PostgreSQL, además de configurar automáticamente la red y los volúmenes necesarios.

1. Clona el repositorio si aún no lo has hecho:
   ```bash
   git clone <tu-repositorio-url>
   cd p5.1
   ```

2. Ejecuta el siguiente comando en la raíz del proyecto para construir y levantar los contenedores en segundo plano:
   ```bash
   docker compose up -d --build
   ```

3. Accede a tu aplicación navegando a [http://localhost:8000](http://localhost:8000)
   Puedes ver y probar todos los endpoints interactivos generados por Swagger UI en: [http://localhost:8000/docs](http://localhost:8000/docs)

4. Para detener los contenedores sin borrar los datos, puedes usar:
   ```bash
   docker compose stop
   ```
   Y para detener y eliminar los contenedores (los datos persistirán gracias al volumen `postgres_data`):
   ```bash
   docker compose down
   ```

## Persistencia de Datos
Los datos generados por PostgreSQL se almacenan de manera persistente en un volumen docker llamado `postgres_data`. Si los contenedores son destruidos, al volverlos a iniciar cargarán los datos existentes.

## Despliegue en Render

Para desplegar la aplicación en Render, sigue estos pasos:

### 1. Preparar Github
Sube tu proyecto actual (incluido el `Dockerfile`, `docker-compose.yml`, etc.) a un repositorio público (o privado) en tu cuenta de GitHub. Asegúrate de no versionar el archivo `alumnos_cursos.db` de sqlite ni los directorios `__pycache__`.

### 2. Crear Servicio de Base de Datos (PostgreSQL)
1. Inicia sesión en [Render.com](https://render.com/).
2. Haz clic en "New +" y selecciona "PostgreSQL".
3. Proporciona un nombre a tu base de datos y configúrala. Las credenciales de render-postgres se crearán automáticamente.
4. Elige el tier gratuito (Free) y crea la base de datos.
5. Copia la URL de conexión interna (Internal Database URL) proporcionada en la pestaña de la base de datos de Render.

### 3. Crear el Servicio Web (App)
1. Haz clic de nuevo en "New +" y selecciona "Web Service".
2. Conecta tu cuenta de GitHub y selecciona el repositorio de este proyecto.
3. Elige el entorno como **Docker** (Render detectará automáticamente tu `Dockerfile`).
4. Selecciona el tier gratuito o el que desees.

### 4. Configurar Variables de Entorno
1. En la pestaña de configuración del "Web Service", localiza la sección de "Environment Variables".
2. Añade una variable de entorno llamada `DATABASE_URL`.
3. Pega la URL de la base de datos de PostgreSQL que copiaste en el paso anterior.
4. Haz clic en "Save Changes" o finaliza la creación del "Web Service".
5. Render comenzará el proceso de compilación (build) y despliegue usando el Dockerfile.

Una vez finalizado, Render te proporcionará una URL pública (p. ej. `https://tu-app-xyz.onrender.com`), que podrás visitar. ¡Esa será la URL de tu API desplegada!

---
*(Nota: El archivo de base de datos local SQLite `alumnos_cursos.db` sólo se mantiene como respaldo secundario y no interfiere con PostgreSQL)*
