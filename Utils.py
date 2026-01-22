from datetime import datetime, timedelta

def obtener_fecha_actual():
    return datetime.now().strftime("%Y-%m-%d")

def parsear_fecha(fecha_str):
    try:
        return datetime.strptime(fecha_str, "%Y-%m-%d")
    except ValueError:
        return None

def esta_en_rango(fecha_str, dias=7):
    fecha_gasto = parsear_fecha(fecha_str)
    if not fecha_gasto:
        return False
    hoy = datetime.now()
    return (hoy - fecha_gasto).days <= dias