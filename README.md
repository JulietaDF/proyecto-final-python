# Proyecto Final - Curso de Python 3F

Este repositorio contiene dos aplicaciones de consola desarrolladas en Python como parte del proyecto integrador del curso:

### 1. Sistema de Gestión de Tickets (`sistema_tickets.py`)
Un sistema interactivo que simula la mesa de ayuda de una empresa.
Características:
  * Generación de tickets con ID único aleatorio (1000-9999).
  * Almacenamiento de datos (Nombre, Sector, Asunto, Problema) en formato JSON para que la información no se pierda al cerrar el programa.
  * Módulo de lectura para buscar y visualizar tickets generados mediante su ID.

### 2. Generador de Contraseñas Seguras (`generador_passwords.py`)
Una herramienta para crear contraseñas robustas a medida.
Características:
  * Menú interactivo para seleccionar el nivel de complejidad (solo letras, números, o alfanumérico con símbolos).
  * Longitud de contraseña dinámica definida por el usuario.
  * Utiliza la librería `secrets` para garantizar aleatoriedad.

## Tecnologías Utilizadas
* Python 3.x
* Librerías nativas: `json`, `random`, `secrets`, `string`, `sys`

---
*Desarrollado por Julieta Di Felice.*