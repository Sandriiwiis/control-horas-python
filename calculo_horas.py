import csv
from datetime import date, timedelta

# --- CONFIGURACIÓN ---
# Fecha de inicio corregida para cuadrar las horas
fecha_inicio = date(2025, 10, 30)
fecha_fin = date(2026, 2, 27)

horas_por_dia = 5

# Feriados y excepciones (Incluye semana de descanso)
feriados_y_excepciones = [
    date(2025, 10, 31), # Día de las Iglesias Evangélicas
    date(2025, 11, 1),  # Día de todos los Santos
    date(2025, 12, 8),  # Inmaculada Concepción
    
    # Semana de descanso
    date(2025, 12, 22), date(2025, 12, 23), date(2025, 12, 24), 
    date(2025, 12, 25), date(2025, 12, 26),
    
    date(2025, 12, 31), # Víspera Año Nuevo
    date(2026, 1, 1),   # Año Nuevo
]

nombre_archivo = 'control_horas_aula_definitivo.csv'

# --- LÓGICA ---

def es_dia_habil(fecha):
    if fecha.weekday() >= 5: return False
    if fecha in feriados_y_excepciones: return False
    return True

datos_csv = []
horas_acumuladas = 0
fecha_actual = fecha_inicio

# Encabezados
datos_csv.append(["Fecha", "Día Semana", "¿Hay Clases?", "Horas del Día", "Horas Acumuladas"])

print(f"Generando calendario...")

while fecha_actual <= fecha_fin:
    horas_hoy = 0
    hay_clases = "No"
    
    # Nombres de días en español
    nombre_dia = fecha_actual.strftime("%A")
    dias_es = {'Monday': 'Lunes', 'Tuesday': 'Martes', 'Wednesday': 'Miércoles', 
               'Thursday': 'Jueves', 'Friday': 'Viernes', 'Saturday': 'Sábado', 'Sunday': 'Domingo'}
    nombre_dia_es = dias_es.get(nombre_dia, nombre_dia)

    if es_dia_habil(fecha_actual):
        horas_hoy = horas_por_dia
        horas_acumuladas += horas_hoy
        hay_clases = "Sí"
    
    # Marcar descanso en el texto
    if date(2025, 12, 22) <= fecha_actual <= date(2025, 12, 26):
        hay_clases = "Descanso"

    datos_csv.append([
        fecha_actual.strftime("%d-%m-%Y"),
        nombre_dia_es,
        hay_clases,
        horas_hoy,
        horas_acumuladas
    ])
    
    fecha_actual += timedelta(days=1)

# --- ESCRIBIR ARCHIVO ---
try:
    with open(nombre_archivo, mode='w', newline='', encoding='utf-8') as archivo:
        escritor = csv.writer(archivo, delimiter=';')
        escritor.writerows(datos_csv)
    print(f"¡Listo! Archivo actualizado: {nombre_archivo}")
except Exception as e:
    print(f"Error al escribir archivo: {e}")

# --- VALIDACIÓN AUTOMÁTICA (CORREGIDA) ---
# Aquí estaba el error: ahora usamos la fecha real del sistema
hoy_real = date.today().strftime("%d-%m-%Y")

encontrado = False
print("-" * 40)
for fila in datos_csv:
    if fila[0] == hoy_real:
        print(f"📅 HOY ES: {hoy_real} ({fila[1]})")
        print(f"📊 Al terminar el día debes llevar: {fila[4]} horas")
        
        if fila[2] == "Sí":
            print("📝 Estado: Hoy tienes clases (+5 horas).")
        elif fila[2] == "Descanso":
            print("zzz Estado: Estás en semana de descanso.")
        else:
            print("zzz Estado: Hoy es feriado o fin de semana.")
        
        encontrado = True
        break

if not encontrado:
    print(f"Hoy ({hoy_real}) el curso ya terminó o aún no empieza.")
print("-" * 40)