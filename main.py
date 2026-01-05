from datetime import date
from config import FECHA_INICIO, FECHA_FIN, FERIADOS
from clases import CalendarioAcademico

def main():
    print("🚀 Iniciando sistema de control de horas...")
    
    # 1. Instanciar la clase importada
    curso = CalendarioAcademico(FECHA_INICIO, FECHA_FIN, FERIADOS)
    
    # 2. Ejecutar lógica
    curso.generar_proyeccion()
    curso.exportar_csv('control_horas_modular.csv')
    
    # 3. Validar hoy
    curso.consultar_dia(date.today())

if __name__ == "__main__":
    main()