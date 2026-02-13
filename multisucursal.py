import simpy
import random
import pandas as pd 
from automatizacionMYS import Lavadero, generador_vehiculos

# --- CONFIGURACIÓN GLOBAL ---
SEMILLA_CENTRAL = 42
TIEMPO_TOTAL = 480 
CANTIDAD_SUCURSALES = 10

def simular_red_empresarial():
    random.seed(SEMILLA_CENTRAL)
    env = simpy.Environment()
    
    # Diccionario para almacenar las sucursales
    red_lavaderos = {}

    print(f"Iniciando simulación centralizada para {CANTIDAD_SUCURSALES} sucursales...")

    for i in range(1, CANTIDAD_SUCURSALES + 1):
        nombre = f"Sucursal_{i:02d}"
        
        # Variamos la capacidad aleatoriamente para simular sucursales de distintos tamaños
        # Algunas tendrán 3 slots, otras 4 y otras 6
        capacidad_sucursal = random.choice([3, 4, 6])
        
        # Instanciamos el objeto
        lavadero = Lavadero(env)
        
        # Sobrescribimos los parámetros por defecto de la clase
        lavadero.capacidad = simpy.Container(env, capacity=capacidad_sucursal, init=capacidad_sucursal)
        lavadero.nombre_visual = nombre
        lavadero.capacidad_max = capacidad_sucursal # Guardamos el dato para el reporte
        
        red_lavaderos[nombre] = lavadero

        # Lanzamos los procesos de llegada para cada sucursal específica
        env.process(generador_vehiculos(env, lavadero, "auto"))
        env.process(generador_vehiculos(env, lavadero, "camion"))

    # Ejecutamos la simulación
    env.run(until=TIEMPO_TOTAL)

    # --- GENERACIÓN DEL REPORTE CENTRALIZADO ---
    datos_reporte = []
    
    for nombre, s in red_lavaderos.items():
        # Calculamos la utilización usando la lógica de tu clase
        utilizacion = (s.uso_acumulado / (s.capacidad_max * TIEMPO_TOTAL)) * 100
        
        datos_reporte.append({
            "Sucursal": nombre,
            "Capacidad (Slots)": s.capacidad_max,
            "Utilización %": round(utilizacion, 2),
            "Vehículos Perdidos": s.vehiculos_perdidos,
            "Estado": "CRÍTICO" if utilizacion > 90 else "ÓPTIMO" if utilizacion > 70 else "SUBOCUPADO"
        })

    # Creamos un DataFrame para mostrar una tabla limpia
    df = pd.DataFrame(datos_reporte)
    
    print("\n" + "="*60)
    print("DASHBOARD CENTRAL DE RENDIMIENTO - RED DE LAVADEROS")
    print("="*60)
    print(df.to_string(index=False))
    print("="*60)
    
    # Guardamos el reporte en un CSV para el "dueño" del negocio
    df.to_csv("reporte_centralizado.csv", index=False)
    print("\nReporte exportado a 'reporte_centralizado.csv' para análisis gerencial.")

if __name__ == "__main__":
    simular_red_empresarial()