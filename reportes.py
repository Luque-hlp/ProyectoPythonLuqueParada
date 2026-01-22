from collections import defaultdict
from datetime import datetime
from gastos_manager import cargar_gastos
from Utils import esta_en_rango

def calcular_totales(gastos):
    total_general = sum(g["monto"] for g in gastos)
    por_categoria = defaultdict(float)
    for g in gastos:
        por_categoria[g["categoria"]] += g["monto"]
    return total_general, dict(por_categoria)

def generar_informe(gastos, titulo="Informe de Gastos"):
    if not gastos:
        return "No hay gastos para mostrar."

    total, por_categoria = calcular_totales(gastos)
    lineas = [f"\n📊 {titulo}", "=" * len(titulo) + "====", ""]
    lineas.append(f"Total general: ${total:.2f}\n")
    lineas.append("Desglose por categoría:")
    for cat, monto in sorted(por_categoria.items(), key=lambda x: x[1], reverse=True):
        lineas.append(f"  - {cat.capitalize()}: ${monto:.2f}")
    return "\n".join(lineas)

def informe_diario():
    hoy = datetime.now().strftime("%Y-%m-%d")
    gastos = [g for g in cargar_gastos() if g["fecha"] == hoy]
    return generar_informe(gastos, "Gastos de Hoy")

def informe_semanal():
    gastos = [g for g in cargar_gastos() if esta_en_rango(g["fecha"], dias=7)]
    return generar_informe(gastos, "Gastos de la Última Semana")

def informe_mensual():
    este_mes = datetime.now().strftime("%Y-%m")
    gastos = [g for g in cargar_gastos() if g["fecha"].startswith(este_mes)]
    return generar_informe(gastos, "Gastos de Este Mes")