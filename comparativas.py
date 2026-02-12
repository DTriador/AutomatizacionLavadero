import matplotlib.pyplot as plt
import numpy as np

# --- DATOS OBTENIDOS DE TUS SIMULACIONES ---
escenarios = ['Escenario Actual (4 Slots)', 'Propuesta Mejora (6 Slots)']
vehiculos_perdidos = [18, 0]  # Datos de tu reporte
utilizacion = [95.25, 86.10]    # Datos de tu reporte

x = np.arange(len(escenarios))
width = 0.35

fig, ax1 = plt.subplots(figsize=(10, 6))

# Gráfico de Barras para Vehículos Perdidos
rects1 = ax1.bar(x - width/2, vehiculos_perdidos, width, label='Vehículos Perdidos', color='#e74c3c')
ax1.set_ylabel('Cantidad de Vehículos', color='#e74c3c', fontsize=12, fontweight='bold')
ax1.tick_params(axis='y', labelcolor='#e74c3c')
ax1.set_ylim(0, max(vehiculos_perdidos) + 5)

# Crear un segundo eje Y para la Utilización
ax2 = ax1.twinx()
rects2 = ax2.bar(x + width/2, utilizacion, width, label='% Utilización', color='#3498db')
ax2.set_ylabel('% Utilización de Capacidad', color='#3498db', fontsize=12, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#3498db')
ax2.set_ylim(0, 110)

# Etiquetas y Título
plt.title('Comparativa de Rendimiento: Escenario Base vs. Optimizado', fontsize=14, fontweight='bold', pad=20)
ax1.set_xticks(x)
ax1.set_xticklabels(escenarios, fontsize=11, fontweight='bold')

# Añadir etiquetas de valor sobre las barras
def autolabel(rects, ax, suffix=""):
    for rect in rects:
        height = rect.get_height()
        ax.annotate(f'{height}{suffix}',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3), textcoords="offset points",
                    ha='center', va='bottom', fontweight='bold')

autolabel(rects1, ax1)
autolabel(rects2, ax2, "%")

fig.tight_layout()
plt.savefig('comparativa_mejoras.png')
print("Gráfico comparativo generado con éxito.")
plt.show()                             