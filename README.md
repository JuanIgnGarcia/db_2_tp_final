# db_2_tp_final

## Descripción

API REST desarrollada con FastAPI para la gestión de personajes utilizando MongoDB como base de datos.

## Características

- **Gestión de Personajes**: Creación, actualización, eliminación y consulta de personajes
- **Estadísticas**: Endpoints para obtener estadísticas sobre clases, razas, objetos mágicos, causas de muerte y retiro
- **Filtros Avanzados**: Consultas complejas con agregaciones de MongoDB
- **Exportación de Datos**: Exportación de personajes a formato CSV
- **Docker Support**: Configuración completa con Docker Compose para facilitar el despliegue
- **Validación de Datos**: Modelos Pydantic para validar la estructura de los datos

## Tecnologías Utilizadas

- **FastAPI**: Framework web moderno y rápido para construir APIs
- **MongoDB**: Base de datos NoSQL para almacenar los personajes
- **Pandas**: Procesamiento y exportación de datos a CSV
- **Docker**: Contenedorización de la aplicación y base de datos

## Instalación

### Prerrequisitos

- Python 3.8 o superior
- Docker y Docker Compose (opcional)
- MongoDB (si no se usa Docker)

### Instalación Local

Instalar las dependencias:

```bash
cd src
pip install -r requirements.txt
```

3. Configurar variables de entorno (opcional):

```bash
export MONGO_URI="mongodb://localhost:27017"
export MONGO_DB="mongo_db"
```

4. Iniciar MongoDB localmente o usar Docker Compose:

```bash
docker-compose up -d
```

5. Ejecutar la aplicación:

```bash
python main.py
```

La API estará disponible en `http://127.0.0.1:8000`

## Modelo de Datos

El modelo `PlayerCharacter` incluye los siguientes campos:

- **Player**: Nombre del jugador
- **Name**: Nombre del personaje
- **Race**: Raza del personaje (Elf, Human, Half-Elf, Half-Orc, etc.)
- **Level**: Nivel del personaje (1-20)
- **Class**: Lista de clases del personaje
- **Subclass**: Lista de subclases (opcional)
- **Type_of_pj**: Tipo de personaje (Combate, Explorador, Rol)
- **Feats**: Lista de dotes
- **Spells**: Lista de hechizos
- **Magic_items**: Lista de objetos mágicos
- **State**: Estado del personaje (Vivo, Muerto, Retirado)
- **Played_sessions**: Número de sesiones jugadas
- **Reason_of_death**: Razón de muerte (opcional)
- **Reason_of_retirement**: Razón de retiro (opcional)

## Documentación Interactiva

- **Swagger UI**: `http://127.0.0.1:8000/docs`

## Docker Compose

El archivo `docker-compose.yml` incluye dos servicios:

1. **mongo**: Contenedor de MongoDB 6.0
2. **app**: Contenedor de la aplicación FastAPI
