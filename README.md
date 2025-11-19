



Tuve muchos problemas para conectarme en la base de datos, logre resolverlo, creo que el problema era que:
1) El "psql" NO estaba dentro del PATH.  Esto lo solucione, pero el problema persistia.
2) Resulta que tengo instaladas las versiones 17 y 18 de postgreSQL, la database "autos" esta dentro de "PostgreSQL 18" -> "Databases" -> "autos" en caso de que a usted le de el mismo problema.

Adicionalmente, durante la documentacion, las generadas automaticamente me parecian correctas, algunas estan hechas a mano, pero la mayoria fueron generadas por el IDE

# 🚗 Sistema de Gestión de Autos y Ventas

Sistema API para la gestión de automóviles y ventas construido con FastAPI y SQLModel.

## 🛠️ Tecnologías Utilizadas

- **FastAPI** - Framework web moderno
- **SQLModel** - ORM y validaciones
- **SQLite** - Base de datos (puede cambiarse)
- **Pydantic** - Validación de datos
- **Python 3.8+** - Lenguaje de programación

## 📋 Prerrequisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)