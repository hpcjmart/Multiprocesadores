

import matplotlib.pyplot as plt

# 1. INTRODUCE AQUÍ TUS TIEMPOS MEDIDOS (en segundos)
t_servidor = {
    1:  17.5999,  # -np 1  (Referencia secuencial T1)
    2:   9.2699,  # -np 2
    4:   4.6054,  # -np 4  (Techo físico del servidor)
    8:   4.5858,  # -np 8  --oversubscribe (Saturación en servidor)
    16:  4.7033,  # -np 16 --oversubscribe (Saturación en servidor)
}
t_slurm_8 = 2.2460  # srun -p mpi --nodes=4 --ntasks-per-node=2 -n 8
t_slurm_16 = 1.1724  # srun -p mpi --nodes=4 --ntasks-per-node=4 -n 16

# 2. CÁLCULO DE SPEED-UP (Sp = T1 / Tp) Y EFICIENCIA
t1 = t_servidor[1]
procs = list(t_servidor.keys())
tiempos_srv = list(t_servidor.values())
speedup_srv = [t1 / t for t in tiempos_srv]
speedup_slurm1 = t1 / t_slurm_8
speedup_slurm2 = t1 / t_slurm_16

print(f"{'Configuración':<28} | {'Tiempo (s)':>10} | {'Speed-up':>9} | {'Eficiencia':>10}")
print("-" * 66)
for p, t, s in zip(procs, tiempos_srv, speedup_srv):
    efic = (s / p) * 100
    nota = " (over)" if p > 4 else ""
    print(f"{f'Servidor (-np {p}){nota}':<28} | {t:>10.4f} | {s:>8.2f}x | {efic:>9.1f}%")

efic_slurm1 = (speedup_slurm1 / 8) * 100
print(f"{'Slurm mpi (4 nodos x 2)':<28} | {t_slurm_8:>10.4f} | {speedup_slurm1:>8.2f}x | {efic_slurm1:>9.1f}%")
efic_slurm2 = (speedup_slurm2 / 16) * 100
print(f"{'Slurm mpi (4 nodos x 4)':<28} | {t_slurm_16:>10.4f} | {speedup_slurm2:>8.2f}x | {efic_slurm2:>9.1f}%")

# 3. GENERACIÓN DE GRÁFICAS (TIEMPO Y ACELERACIÓN)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

# --- Panel izquierdo: Tiempos de ejecución ---
etiquetas = ['Srv\n1p', 'Srv\n2p', 'Srv\n4p', 'Srv\n8p*', 'Srv\n16p*', 'Slurm\n8p (4x2)', 'Slurm\n16p (4x4)']
valores_t = tiempos_srv + [t_slurm_8] + [t_slurm_16]
colores = ['#3b82f6', '#3b82f6', '#3b82f6', '#1d4ed8', '#1d4ed8', '#ffb981', '#ff81b9']

barras = ax1.bar(etiquetas, valores_t, color=colores, edgecolor='black', linewidth=0.7)
ax1.set_title('Tiempo de Ejecución (menor es mejor)', fontweight='bold')
ax1.set_ylabel('Tiempo (segundos)')
ax1.grid(axis='y', linestyle='--', alpha=0.5)
for barra in barras:
    h = barra.get_height()
    ax1.annotate(f'{h:.2f}s', xy=(barra.get_x() + barra.get_width() / 2, h),
                 xytext=(0, 3), textcoords='offset points', ha='center', fontsize=9)

# --- Panel derecho: Curva de Speed-up ---
ax2.plot(procs, procs, '--', color='gray', label='Escalado Lineal Ideal ($S_p = p$)')
ax2.plot(procs, speedup_srv, 'o-', color='#2563eb', linewidth=2, markersize=7,
         label='Servidor Local (4 cores físicos)')
ax2.scatter([8], [speedup_slurm1], color='#ffb981', edgecolor='black', s=160, zorder=5,
            marker='*', label=f'Slurm partición mpi (8 cores): {speedup_slurm1:.2f}x')
ax2.scatter([16], [speedup_slurm2], color='#ff81b9', edgecolor='black', s=160, zorder=5,
            marker='*', label=f'Slurm partición mpi (16 cores): {speedup_slurm2:.2f}x')

# Línea vertical indicando el límite físico del servidor
ax2.axvline(x=4, color='#ef4444', linestyle=':', linewidth=1.5, label='Techo físico servidor (4 cores)')

ax2.set_title('Aceleración / Speed-up ($S_p = T_1 / T_p$)', fontweight='bold')
ax2.set_xlabel('Número de procesos MPI (p)')
ax2.set_ylabel('Speed-up ($S_p$)')
ax2.set_xticks([1, 2, 4, 8, 16])
ax2.grid(True, linestyle='--', alpha=0.5)
ax2.legend(loc='upper left', fontsize=8.5)

plt.tight_layout()
plt.show()
