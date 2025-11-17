# 🚗 API Trabajo Practivo Ventas Autos

## 🌟 Características Principales

* **API RESTful** para la gestión de entidades ([Autos], [Ventas]).
* **Validación de datos** a través de Pydantic.
* **Persistencia** con SQLAlchemy.
* Manejo de **relaciones** entre modelos.

---

## 🚀 Requisitos de Instalación

Antes de empezar, asegúrate de tener instalado lo siguiente:

* **Python:** Versión 3.8 o superior.
* **Base de datos:** PostgreSQL.

---

## ⚙️ Instalación y Configuración

Sigue estos pasos para configurar y ejecutar el proyecto en tu entorno local.

### 1. Clonar el Repositorio

```bash
git clone 
cd TrabajoPracticoVentasAutos
```

### 2. Crear y Activar el Entorno Virtual

**En sistemas Unix/macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**En Windows (Command Prompt):**

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar Dependencias

Instala todas las librerías necesarias:

```bash
pip install -r requirements.txt
```

### 4. Configuración de la Base de Datos

1.  **Configurar la conexión:** Edita el archivo database.py y configura la variable de conexion.
    ```bash
    # Ejemplo de variable 
    DATABASE_URL="[cadena de conexión a tu DB]"
    ```


-----

## ▶️ Ejecución del Proyecto

El proyecto utiliza **FastAPI** y se ejecuta a través de **Uvicorn**.

1.  Asegúrate de que tu entorno virtual esté activo.
2.  Ejecuta la aplicación, asumiendo que el punto de entrada es `main.py`:

```bash
venv\Scripts\activate
uvicorn main:app --reload
```

Una vez que se inicie, la API estará disponible en `http://127.0.0.1:8000`.

### Documentación de la API

Puedes acceder a la documentación interactiva (Swagger UI) en:

  * **Docs:** `http://127.0.0.1:8000/docs`
  * **Redoc:** `http://127.0.0.1:8000/redoc`

-----

## 📁 Estructura del Proyecto

```
[nombre-del-proyecto]/
├── autos.py                # Endpoints de autos
├── ventas.py               # Endpoints de ventas 
├── repository.py           # Lógica de las Consultas 
├── models.py               # Modelos de SQLAlchemy 
├── main.py                 # Punto de entrada de la aplicación FastAPI
├── database.py             # Configuración de la sesión de la DB
├── requirements.txt        # Dependencias del proyecto
└── README.md
```

```
```