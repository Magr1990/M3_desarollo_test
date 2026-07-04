# Portafolio de QA: Ecosistema Web Club de Corredores VeloRaptors (Módulo 3)

Este repositorio contiene la evolución práctica de la estrategia de Aseguramiento de la Calidad (QA) y Pruebas Automatizadas para el bloque transaccional **T1 (MVP)** de la plataforma web de **VeloRaptors**, extendido para dar cumplimiento a las directrices del **Módulo 3**.

El proyecto demuestra la aplicación de técnicas avanzadas de diseño de pruebas: clasificación de requerimientos, diseño exhaustivo de casos de prueba con formatos institucionales, partición de clases de equivalencia, análisis de valores límite (BVA) y planificación de pruebas de carga masiva en Python 3.x.

## 📈 Alcance de las Evaluaciones de este Hito (M3)
* **Historias de Usuario Cubiertas:**
  * **HU 2 (Registro de Corredor):** Implementación del modelo de datos completo para el registro de corredores, incluyendo validaciones estrictas para la edad (entre 18 y 79 años) y la unicidad del correo electrónico.
  * **HU 10 (Carga de Información de Carreras):** Carga de carreras con un conjunto de datos completo. Se implementan y prueban criterios de aceptación específicos para el campo `costo`:
      - No puede ser nulo.
      - Debe ser un valor numérico.
      - No puede ser negativo.
      - Debe ser mayor a 1500 y menor o igual a 99999999.

## 🛠️ Tecnologías Utilizadas
* **Lenguaje Core:** Python 3.x
* **Framework de Testing:** `unittest` (Librería estándar nativa de Python)
* **Metodología:** Testing Ágil / Pruebas de Caja Negra (Partición de Equivalencia, Análisis de Valores Límite).

## 📂 Estructura del Repositorio
* `codigo_sistema.py`: Backend lógico simulado bajo POO que implementa las restricciones de negocio actualizadas para el registro de corredores (HU 2) y la carga de carreras con validaciones de costo (HU 10).
* `test_sistema.py`: Suite de pruebas automatizadas con `unittest` que valida exhaustivamente las reglas de negocio de edad y costo, utilizando técnicas de BVA y clases de equivalencia.

## 🚀 Cómo Ejecutar las Pruebas

1. Clona este repositorio en tu entorno local:
   ```bash
   git clone https://github.com/magr1990/M3_desarollo_test.git