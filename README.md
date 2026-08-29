# 🐾 PySide Mascotas
 
Aplicación de escritorio en **modo oscuro** para gestionar el catálogo de mascotas adoptables de un refugio. CRUD completo desarrollado con **PySide6 (Qt for Python)**, **QDarkStyle**, **SQLAlchemy**, **Alembic** y **MySQL**.
 
## 📋 Requisitos previos
 
- **Python 3.13.x** (PySide6 aún no publica ruedas para 3.14+)
- **MySQL Server** (local o remoto) y **MySQL Workbench** (opcional, para administración visual)
- **Git**
## 🚀 Instalación (clonar el repo)
 
### 1) Clonar el repositorio
 
```bash
git clone <URL_DEL_REPOSITORIO>
cd pyside_mascotas
```
 
### 2) Crear y activar el entorno virtual
 
En Windows:
```bash
python -m venv .venv1
.venv1\Scripts\activate
```
En macOS/Linux:
```bash
python3.13 -m venv .venv1
source .venv1/bin/activate
```
Sólo activar con PowerShell
```power
.\.venv1\Scripts\activate.ps1
```
Con CMD
```bash
.\.venv1\Scripts\activate.bat
```
> Confirmá que la terminal muestra `(.venv1)` al inicio de la línea antes de continuar.
 
### 3) Actualizar pip e instalar dependencias
 
```bash
python -m pip install --upgrade pip
pip install PySide6 qdarkstyle SQLAlchemy Alembic python-dotenv PyMySQL cryptography
```
 
> `cryptography` es necesaria para la autenticación `caching_sha2_password` de MySQL 8+.
 
### 4) Crear la base de datos
 
En MySQL Workbench (o por consola), ejecutar:
 
```sql
CREATE DATABASE IF NOT EXISTS pyside_mascotas_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;
```
 
### 5) Configurar variables de entorno
 
Crear un archivo **`.env`** en la raíz del proyecto (no se sube al repositorio) con tus propias credenciales:
 
```
DB_USER=root
DB_PASS=tu_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=pyside_mascotas_db
```
 
> ⚠️ Nunca subir este archivo a un repositorio público. Incluirlo en `.gitignore`.
 
### 6) Verificar la conexión a la base de datos
 
```bash
python database.py
```
 
Deberías ver un mensaje como:
```
✅ Conexión exitosa: <sqlalchemy.engine.base.Connection object at 0x...>
```
 
### 7) Aplicar las migraciones (crear las tablas)
 
```bash
python migrate.py
```
 
Esto genera y aplica automáticamente las migraciones de Alembic, creando la tabla `mascotas` en la base de datos.
 
### 8) (Opcional) Insertar datos de ejemplo
 
```sql
INSERT INTO mascotas (nombre, especie, peso) VALUES
('Firulais', 'Perro', 12.50),
('Michi', 'Gato', 4.20),
('Piolín', 'Ave', 0.35);
```
 
### 9) Ejecutar la aplicación
 
```bash
python app.py
```
 
## 🧱 Estructura del proyecto
 
```
pyside_mascotas/
├── app.py                     # Punto de entrada de la aplicación
├── database.py                # Configuración de conexión (engine, Session, Base)
├── migrate.py                 # Script para automatizar migraciones con Alembic
├── .env                        # Variables de entorno (no versionado)
├── alembic.ini                 # Configuración de Alembic
├── alembic/                    # Migraciones generadas por Alembic
├── models/
│   └── mascota.py              # Modelo ORM de la tabla 'mascotas'
├── services/
│   └── mascota_service.py      # Lógica de acceso a datos (CRUD)
└── views/
    ├── home_view.py             # Vista de listado (Inicio)
    └── form_view.py             # Vista de formulario (alta/edición)
```
 
## ⚙️ Tecnologías utilizadas
 
| Tecnología      | Uso                                             |
|-----------------|--------------------------------------------------|
| PySide6         | Interfaz gráfica de escritorio (Qt for Python)   |
| QDarkStyle      | Tema oscuro de la aplicación                     |
| SQLAlchemy      | ORM para modelado y consultas a MySQL            |
| Alembic         | Migraciones automáticas del esquema de BD        |
| python-dotenv   | Carga de variables de entorno desde `.env`       |
| PyMySQL         | Conector Python-MySQL                            |
| cryptography    | Soporte para autenticación MySQL 8+              |
 
## ✨ Funcionalidades
 
- 📋 **Listar** mascotas registradas en una tabla adaptable (dashboard).
- ➕ **Agregar** nuevas mascotas mediante formulario con validaciones.
- ✏️ **Editar** una mascota existente haciendo doble clic sobre su fila.
- 🗑️ **Eliminar** una mascota con confirmación previa.
- 🌙 Interfaz completa en **modo oscuro** desde el primer arranque.
## 🛠️ Problemas comunes
 
**Error `Can't load plugin: sqlalchemy.dialects:driver`** al migrar:
Verificá que `alembic/env.py` esté sobreescribiendo la URL con `config.set_main_option("sqlalchemy.url", DATABASE_URL)` justo después de `config = context.config`, antes de cualquier otra configuración.
 
**Error de autenticación con MySQL (`caching_sha2_password`):**
Confirmá que `cryptography` esté instalado en el entorno virtual activo.
 
**PyCharm no encuentra Python 3.13:**
Descargalo manualmente desde [python.org](https://www.python.org/downloads/), marcando la opción "Add python.exe to PATH" durante la instalación, y luego seleccionalo como intérprete base en PyCharm.
 
## 📄 Licencia
 
Este proyecto fue desarrollado con fines educativos.
