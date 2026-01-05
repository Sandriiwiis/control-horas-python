# 🐍 Control de Horas Académicas (Versión Pro)

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg?style=for-the-badge&logo=python&logoColor=white)
![Architecture](https://img.shields.io/badge/Architecture-Modular%20POO-red.svg?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Finalizado-brightgreen.svg?style=for-the-badge)

## 📄 Descripción
Este proyecto calcula el progreso real de horas en el aula virtual para el Bootcamp Full Stack Python. 

A diferencia de un script lineal básico, esta versión ha sido refactorizada utilizando **Programación Orientada a Objetos (POO)** y una **Arquitectura Modular**, separando la configuración de la lógica de negocio para simular un entorno de desarrollo profesional.

## 🛠️ Estructura del Proyecto
El código se divide en tres módulos principales para facilitar el mantenimiento y la escalabilidad:

* **`config.py`**: Contiene las constantes globales, fechas de inicio/fin y el conjunto (Set) de feriados.
* **`clases.py`**: Contiene la clase `CalendarioAcademico`, encargada de toda la lógica de cálculo y exportación.
* **`main.py`**: Punto de entrada del programa donde se instancia la clase y se ejecutan los procesos.

## ✨ Características y Mejoras
* **POO (Encapsulamiento)**: Toda la lógica reside en una clase reutilizable.
* **Rendimiento**: Uso de `Sets` para la búsqueda instantánea de feriados.
* **Robustez**: Mapeo numérico de días de la semana (evita errores por idioma del sistema operativo).
* **Escalabilidad**: Uso de `csv.DictWriter` para manejar los datos de forma estructurada.
* **Clean Code**: Cumplimiento de estándares básicos de estilo Python.

## 🚀 Instalación y Uso

### 1. Prerrequisitos
Necesitas tener instalado **Python 3.10** o superior. No se requieren librerías externas.

### 2. Clonar el repositorio
Abre tu terminal y ejecuta:
```bash
git clone https://github.com/Sandriiwiis/control-horas-python.git
cd control-horas-python
```

### 3. Ejecución
Para generar el reporte, ejecuta el archivo principal:
```bash
python main.py
```

### 4. Resultados
## 4. Resultados

| Plataforma | Resultado Esperado | Detalles |
| :--- | :--- | :--- |
| **💻 Consola** | Resumen de estado | Indica si cumples la meta de horas al día de hoy. |
| **📊 Excel** | Archivo Exportado | Genera `control_horas_modular.csv` listo para análisis. |

> **💡 Tip:** El archivo está configurado con separador de **punto y coma (;)** para compatibilidad total con Excel en español.
### 📊 Ejemplo de Salida (Consola)

```text
🚀 Iniciando sistema de control de horas...
🔄 Procesando calendario...
✅ Archivo exportado: control_horas_modular.csv

--------------------------------------------------

🗓 ESTADO AL: 05-01-2026 (Lunes)
📊 Horas acumuladas: 200
📝 Estado: Hoy tienes clases (+5 horas).

--------------------------------------------------
```
---
<div align="center">
  
  **Creado con ❤️ por Sandra**
  
  [![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/sandra-cisternas-chinga-566505119)
  
</div>
