from datetime import date, timedelta

# --- CONSTANTES DE CONFIGURACIÓN ---

FECHA_INICIO = date(2025, 10, 30)
FECHA_FIN = date(2026, 2, 27)
HORAS_POR_DIA = 5

DESCANSO_INICIO = date(2025, 12, 22)
DESCANSO_FIN = date(2025, 12, 26)

# Feriados base
FERIADOS = {
    date(2025, 10, 31),
    date(2025, 11, 1),
    date(2025, 12, 8),
    date(2025, 12, 24),
    date(2025, 12, 25),
    date(2025, 12, 31),
    date(2026, 1, 1),
}

# Agregamos los días de descanso al set de feriados
fecha_tmp = DESCANSO_INICIO
while fecha_tmp <= DESCANSO_FIN:
    FERIADOS.add(fecha_tmp)
    fecha_tmp += timedelta(days=1)