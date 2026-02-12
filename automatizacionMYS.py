import simpy
import random
import matplotlib.pyplot as plt

# --- CONFIGURACIÓN DE PARÁMETROS ---
SEMILLA = 42
CAPACIDAD_LAVADERO = 4  # Slots totales
MAX_COLA = 5
TIEMPO_SIMULACION = 480  # 8 horas

# Distribuciones (Media, Rango)
T_LLEGADA_AUTO = (5, 1)
T_LLEGADA_CAMION = (30, 5)
T_LAVADO_AUTO = (12, 4)
T_LAVADO_CAMION = (45, 10)

class Lavadero:
    def __init__(self, env):
        self.env = env
        self.capacidad = simpy.Container(env, capacity=CAPACIDAD_LAVADERO, init=CAPACIDAD_LAVADERO)
        self.cola = 0
        self.vehiculos_perdidos = 0
        
        # Listas para recolectar datos para los gráficos
        self.history_t = [0]
        self.history_slots = [0]
        self.history_cola = [0]
        self.uso_acumulado = 0.0
        self.ultimo_cambio_t = 0.0

    def registrar(self):
        """ Registra el estado actual para graficar y calcular utilización """
        ahora = self.env.now
        slots_ocupados = CAPACIDAD_LAVADERO - self.capacidad.level
        
        # Cálculo de utilización (área bajo la curva)
        self.uso_acumulado += (CAPACIDAD_LAVADERO - self.capacidad.level) * (ahora - self.ultimo_cambio_t)
        self.ultimo_cambio_t = ahora
        
        # Datos para el gráfico
        self.history_t.append(ahora)
        self.history_slots.append(slots_ocupados)
        self.history_cola.append(self.cola)

    def lavar(self, nombre, slots, tiempo_lavado):
        # 1. Validación de cola
        if self.cola >= MAX_COLA:
            self.vehiculos_perdidos += 1
            return

        self.cola += 1
        self.registrar()
        
        # 2. Espera de turno y slots
        yield self.capacidad.get(slots)
        
        self.cola -= 1
        self.registrar()
        
        # 3. Proceso de lavado
        yield self.env.timeout(tiempo_lavado)
        
        # 4. Salida
        self.registrar()
        yield self.capacidad.put(slots)
        self.registrar()

def generador_vehiculos(env, lavadero, tipo):
    i = 0
    while True:
        if tipo == "auto":
            yield env.timeout(random.uniform(T_LLEGADA_AUTO[0]-T_LLEGADA_AUTO[1], T_LLEGADA_AUTO[0]+T_LLEGADA_AUTO[1]))
            dur = random.uniform(T_LAVADO_AUTO[0]-T_LAVADO_AUTO[1], T_LAVADO_AUTO[0]+T_LAVADO_AUTO[1])
            env.process(lavadero.lavar(f"Auto {i}", 1, dur))
        else:
            yield env.timeout(random.uniform(T_LLEGADA_CAMION[0]-T_LLEGADA_CAMION[1], T_LLEGADA_CAMION[0]+T_LLEGADA_CAMION[1]))
            dur = random.uniform(T_LAVADO_CAMION[0]-T_LAVADO_CAMION[1], T_LAVADO_CAMION[0]+T_LAVADO_CAMION[1])
            env.process(lavadero.lavar(f"Camión {i}", 2, dur))
        i += 1

# --- EJECUCIÓN ---
random.seed(SEMILLA)
env = simpy.Environment()
lavadero_central = Lavadero(env)

env.process(generador_vehiculos(env, lavadero_central, "auto"))
env.process(generador_vehiculos(env, lavadero_central, "camion"))

env.run(until=TIEMPO_SIMULACION)

# Resultados finales
utilizacion = (lavadero_central.uso_acumulado / (CAPACIDAD_LAVADERO * TIEMPO_SIMULACION)) * 100
print(f"Utilización promedio: {utilizacion:.2f}%")
print(f"Vehículos perdidos: {lavadero_central.vehiculos_perdidos}")

# --- GENERAR GRÁFICOS ---
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

# Subplot 1: Ocupación
ax1.step(lavadero_central.history_t, lavadero_central.history_slots, where='post', color='blue', label='Slots Ocupados')
ax1.set_ylabel('Slots Ocupados')
ax1.set_title(f'Simulación Lavadero (Utilización: {utilizacion:.1f}%)')
ax1.set_ylim(0, 5)
ax1.grid(True, alpha=0.3)

# Subplot 2: Cola
ax2.step(lavadero_central.history_t, lavadero_central.history_cola, where='post', color='red', label='Vehículos en Cola')
ax2.set_ylabel('Longitud de la Cola')
ax2.set_xlabel('Tiempo (minutos)')
ax2.set_ylim(0, 6)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.show() 