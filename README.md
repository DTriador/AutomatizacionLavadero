#  Simulación de Lavadero Multimodal: Análisis de Capacidad y Colas

Este repositorio contiene un modelo de **Simulación de Eventos Discretos (DES)** desarrollado en Python para la cátedra de **Modelos y Simulación**. El proyecto automatiza el control de un lavadero con demanda mixta (autos y camiones) para evaluar su eficiencia operativa.

##  Descripción del Escenario
El lavadero opera con un sistema de recursos compartidos definidos por "slots":
* **Capacidad Total:** 4 slots.
* **Consumo por Vehículo:** * 1 Auto = 1 slot.
    * 1 Camión = 2 slots.
* **Restricción de Cola:** Máximo 5 vehículos en espera. Si la cola está llena, el vehículo se retira (pérdida de cliente).

### Parámetros Estocásticos
| Entidad | Intervalo de Arribo | Tiempo de Lavado |
| :--- | :--- | :--- |
| **Auto** | $5 \pm 1$ min | $12 \pm 4$ min |
| **Camión** | $30 \pm 5$ min | $45 \pm 10$ min |

##  Stack Tecnológico
* **Lenguaje:** Python 3.8
* **IDE:** Visual Studio Code
* **Librerías Principales:**
    * `simpy`: Motor de simulación para la gestión de procesos y recursos.
    * `matplotlib`: Generación de visualizaciones y gráficos de estado.

## Análisis de Resultados
El sistema genera automáticamente dos indicadores clave para la toma de decisiones:
* **Utilización de Recursos:** Mide el porcentaje de ocupación de los slots. En el escenario base, se detectó una utilización del 95.25%, indicando saturación.
* **Dinámica de Cola:** Visualiza los picos de espera. Se registraron 18 vehículos perdidos debido a la restricción de la cola.

## Propuesta de Mejora
Se incluye un análisis comparativo donde se incrementa la capacidad a 6 slots. Los resultados demuestran que esta expansión elimina por completo la pérdida de clientes y estabiliza la utilización en un 86%, optimizando el nivel de servicio.

## Futuras Implementaciones e IA
Como perspectiva a futuro, se plantea:
* **Machine Learning:** Para la predicción de horas pico basada en datos históricos.
* **Visión Artificial:** Detección automática del tipo de vehículo y gestión de acceso a slots mediante cámaras.
