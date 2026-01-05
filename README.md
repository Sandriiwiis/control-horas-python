# 🐍 Control de Horas - Bootcamp Full Stack Python

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-En%20Desarrollo-green.svg?style=for-the-badge)
![Bootcamp](https://img.shields.io/badge/Bootcamp-Full%20Stack-orange.svg?style=for-the-badge)

## 📄 Descripción
Este proyecto es un script automatizado en **Python** diseñado para llevar el control, proyección y cálculo de horas de estudio para el Bootcamp "Desarrollo de Aplicaciones Full Stack Python Trainee".

El script genera un archivo `.csv` detallado que permite visualizar el progreso diario, considerando feriados y pausas académicas.

## ✨ Características Principales
* 📅 **Cálculo de fechas:** Genera un calendario desde el 30 de Octubre 2025 hasta el 27 de Febrero 2026.
* ⏳ **Acumulación de horas:** Suma 5 horas diarias de lunes a viernes.
* 🚫 **Gestión de excepciones:** Excluye automáticamente:
    * Fines de semana.
    * Feriados nacionales de Chile.
    * Semana de receso académico (22 al 26 de Diciembre).
* 📊 **Exportación a Excel:** Genera un archivo `control_horas_aula_definitivo.csv` formateado con punto y coma (`;`) para correcta visualización en Excel español.
* ✅ **Validación en tiempo real:** Al ejecutarlo, indica en consola si cumples con la meta de horas acumuladas a la fecha actual.

## 🛠️ Tecnologías Utilizadas
* **Python 3**
* Librería `datetime` (Manejo de fechas y deltas).
* Librería `csv` (Escritura y formato de archivos).

## 🚀 Cómo usar este proyecto

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/Sandriiwiis/control-horas-python.git](https://github.com/Sandriiwiis/control-horas-python.git)
