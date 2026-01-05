import csv
from datetime import date, timedelta
from config import DESCANSO_INICIO, DESCANSO_FIN, HORAS_POR_DIA

class CalendarioAcademico:
    """Clase encargada de la lógica de negocio."""
    
    DIAS_SEMANA = {
        0: 'Lunes', 1: 'Martes', 2: 'Miércoles', 3: 'Jueves',
        4: 'Viernes', 5: 'Sábado', 6: 'Domingo'
    }

    def __init__(self, inicio: date, fin: date, feriados: set):
        self.inicio = inicio
        self.fin = fin
        self.feriados = feriados
        self.datos = []

    def _es_dia_habil(self, fecha: date) -> bool:
        if fecha.weekday() >= 5: return False
        if fecha in self.feriados: return False
        return True

    def _obtener_estado(self, fecha: date, es_habil: bool) -> str:
        if es_habil: return "Sí"
        elif DESCANSO_INICIO <= fecha <= DESCANSO_FIN: return "Descanso"
        return "No"

    def generar_proyeccion(self):
        horas_acumuladas = 0
        fecha_actual = self.inicio
        
        while fecha_actual <= self.fin:
            horas_hoy = 0
            es_habil = self._es_dia_habil(fecha_actual)
            
            if es_habil:
                horas_hoy = HORAS_POR_DIA
                horas_acumuladas += horas_hoy
            
            self.datos.append({
                "Fecha": fecha_actual.strftime("%d-%m-%Y"),
                "Día Semana": self.DIAS_SEMANA[fecha_actual.weekday()],
                "¿Hay Clases?": self._obtener_estado(fecha_actual, es_habil),
                "Horas del Día": horas_hoy,
                "Horas Acumuladas": horas_acumuladas
            })
            fecha_actual += timedelta(days=1)
        return horas_acumuladas

    def exportar_csv(self, nombre_archivo: str):
        columnas = ["Fecha", "Día Semana", "¿Hay Clases?", "Horas del Día", "Horas Acumuladas"]
        try:
            with open(nombre_archivo, mode='w', newline='', encoding='utf-8') as archivo:
                writer = csv.DictWriter(archivo, fieldnames=columnas, delimiter=';')
                writer.writeheader()
                writer.writerows(self.datos)
            print(f"✅ Archivo exportado: {nombre_archivo}")
        except PermissionError:
            print(f"❌ Error: Cierra el archivo '{nombre_archivo}' primero.")

    def consultar_dia(self, fecha_consulta: date):
        fecha_str = fecha_consulta.strftime("%d-%m-%Y")
        encontrado = False
        print("-" * 50)
        for fila in self.datos:
            if fila["Fecha"] == fecha_str:
                print(f"📅 ESTADO AL: {fecha_str} ({fila['Día Semana']})")
                print(f"📊 Horas acumuladas: {fila['Horas Acumuladas']}")
                print(f"📝 Estado: {fila['¿Hay Clases?']}")
                encontrado = True
                break
        if not encontrado: print(f"⚠️ Fecha fuera de rango.")
        print("-" * 50)