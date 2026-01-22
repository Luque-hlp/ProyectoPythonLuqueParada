import json
import os
from Utils import obtener_fecha_actual

ARCHIVO_GASTOS = "gastos.json"

def cargar_gastos():
    if not os.path.exists(ARCHIVO_GASTOS):
        return []
    with open(ARCHIVO_GASTOS, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def guardar_gastos(gastos):
    with open(ARCHIVO_GASTOS, "w", encoding=" utf-8") as f:
        json.dump(gastos, f, indent=4, ensure_ascii=False)

def agregar_gasto(categoria, monto, descripcion=""):
    gastos = cargar_gastos()
    nuevo_gasto = {
        "fecha": obtener_fecha_actual(),
        "categoria": categoria.strip().lower(),
        "monto": float(monto),
        "descripcion": descripcion.strip()
    }
    gastos.append(nuevo_gasto)
    guardar_gastos(gastos)
    print("✅ Gasto registrado correctamente.")

def listar_gastos(filtro_categoria=None, rango_dias=None):
    gastos = cargar_gastos()
    resultado = gastos

    if filtro_categoria:
        cat = filtro_categoria.strip().lower()
        resultado = [g for g in resultado if g["categoria"] == cat]

    if rango_dias is not None:
        from Utils import esta_en_rango
        resultado = [g for g in resultado if esta_en_rango(g["fecha"], rango_dias)]

    return resultado