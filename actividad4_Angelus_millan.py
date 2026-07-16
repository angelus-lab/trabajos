"""
=============================================================
INGENIERÍA TÉRMICA — UNII  |  Clase 4  |  10 Marzo 2026
ACTIVIDAD PARA ENTREGA (sube tu solución a NEOLMS)
Tema: Ciclo Brayton — rp óptimo, sensibilidad y motor real
=============================================================
Guarda como:  actividad4_TuNombre.py
Sube en NEOLMS → Actividad 4
"""

import numpy as np
import matplotlib.pyplot as plt

# ─────────────────────────────────────────────
# FUNCIÓN BASE — NO MODIFICAR
# ─────────────────────────────────────────────
CP    = 1.005
GAMMA = 1.4
EXP   = (GAMMA - 1.0) / GAMMA

def brayton(T1, P1, rp, T3, eta_C, eta_T, mdot=1.0):
    T2s = T1 * rp**EXP
    T2  = T1 + (T2s - T1) / eta_C
    T4s = T3 / rp**EXP
    T4  = T3 - eta_T * (T3 - T4s)
    w_C   = CP * (T2 - T1)
    w_T   = CP * (T3 - T4)
    w_net = w_T - w_C
    q_in  = CP * (T3 - T2)
    eta_th = w_net / q_in if q_in > 0 else 0.0
    r_w    = w_C / w_T    if w_T  > 0 else float('inf')
    return dict(T1=T1, T2s=T2s, T2=T2, T3=T3, T4s=T4s, T4=T4,
                w_C=w_C, w_T=w_T, w_net=w_net, q_in=q_in,
                eta_th=eta_th, r_w=r_w, W_net=mdot*w_net)


# ─────────────────────────────────────────────
# EJERCICIO 1 — rp óptimo para w_neto máximo
# ─────────────────────────────────────────────
# Caso base: T3=1300 K, etaC=0.85, etaT=0.88, T1=300 K
# Barrido rp de 2 a 30. ¿En qué rp se maximiza w_net?
# 
#en la parte superior es bastante plana (como habrás notado si graficaste el código). 
# Por lo tanto, operar a un $r_p=10$ produce una penalización de rendimiento de trabajo neto casi insignificante (menos del 1.5%)
# ─────────────────────────────────────────────

rp_range = np.linspace(2, 30, 300)

# TODO 1a: Calcula w_net para cada rp y guarda en lista
wn_list = []
for rp in rp_range:
    r = brayton(300, 100, rp, 1300, 0.85, 0.88)
    wn_list (r['w_net']) 
    pass

wn_arr = np.array(wn_list)

# TODO 1b: Encuentra rp óptimo (índice del máximo)
rp_opt =rp_range[np.argmax(wn_arr)]
wn_max = wn_arr.max()

# TODO 1c: Calcula w_net en rp=10
r_10   = brayton(300, 100, 10, 1300, 0.85, 0.88)
wn_10  = r_10['w_net']
perdida_pct = (wn_max - wn_10) / wn_max * 100

print("=== EJERCICIO 1: rp óptimo ===")
print(f"  rp_opt      = {rp_opt:.1f}")
print(f"  w_net_max   = {wn_max:.1f} kJ/kg")
print(f"  w_net_rp10  = {wn_10:.1f} kJ/kg")
print(f"  Pérdida     = {perdida_pct:.1f}%")

# TODO 1d: Gráfica de w_net vs rp con línea vertical en rp=10 y rp_opt
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(rp_range, wn_arr, label="w_net", color="tab:blue", lw=2)
ax.axvline(10, color="gray", linestyle="--", label="rp = 10 (Caso Base)")
ax.axvline(rp_opt, color="tab:red", linestyle=":", lw=2, label=f"rp_opt = {rp_opt:.1f}")
ax.set_xlabel("Relación de presiones rp")
ax.set_ylabel("Trabajo neto [kJ/kg]")
ax.set_title("w_net vs rp — Caso base (T3=1300 K)")
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("brayton_rp_optimo.png", dpi=150)
plt.show()


# ─────────────────────────────────────────────
# EJERCICIO 2 — Sensibilidad a eta_C
# ─────────────────────────────────────────────
# Varía eta_C de 0.75 a 0.95 en pasos de 0.05
# Mantén: eta_T=0.88, rp=10, T3=1300 K, T1=300 K
# Grafica eta_th y w_net vs eta_C
# ¿La relación es lineal?
# ─────────────────────────────────────────────

etaC_vals = np.arange(0.75, 0.96, 0.05)

eta_th_list = []
wn_list2    = []

for etaC in etaC_vals:
    r2 = brayton(300, 100, 10, 1300, etaC, 0.88)
    eta_th_list.append(r2['eta_th'])
    wn_list2.append(r2['w_net'])
    # TODO 2a: Llama a brayton con cada eta_C y guarda resultados
    pass

print("\n=== EJERCICIO 2: Sensibilidad a eta_C ===")
for etaC, eth, wn in zip(etaC_vals, eta_th_list, wn_list2):
    print(f"  etaC={etaC:.2f}  eta_th={eth*100:.1f}%  w_net={wn:.1f} kJ/kg")

# TODO 2b: Gráfica de eta_th y w_net vs eta_C
# Usa dos ejes Y (ax.twinx()) o dos subgráficas
fig2, ax1 = plt.subplots(figsize=(7, 4))
ax2 = ax1.twinx()
ax1.set_xlabel('Eficiencia del Compresor (eta_C)')
ax1.set_ylabel('Eficiencia Térmica [%]', color='g')
ax2.set_ylabel('Trabajo Neto [kJ/kg]', color='b')
ax1.set_title('Sensibilidad a eta_C (T3=1300K, rp=10)')
ax1.grid(True, alpha=0.3)
fig2.legend(loc="upper left", bbox_to_anchor=(0.15, 0.85))
plt.tight_layout()
plt.show()
# TODO 2c: ¿La relación es lineal? Escribe tu respuesta en un comentario.
# RESPUESTA: ...No, la relación no es estrictamente lineal. El trabajo consumido por el compresor (y por tanto el trabajo neto y la eficiencia)
# es inversamente proporcional a eta_C (w_C = w_C_ideal / eta_C). Esto genera una curva, aunque en intervalos pequeños pueda parecer una línea recta.


# ─────────────────────────────────────────────
# EJERCICIO 3 — Motor de avión en crucero
# ─────────────────────────────────────────────
# Condiciones de tropopausa (11 000 m):
#   T1 = 216 K,  P1 = 22.6 kPa,  rp = 30
#   T3 = 1700 K, eta_C = 0.88,   eta_T = 0.90
#   mdot = 100 kg/s
# ─────────────────────────────────────────────

# TODO 3a: Llama a brayton() con estos datos
crucero = None   # <- brayton(...)

print("\n=== EJERCICIO 3: Motor en Crucero ===")
if crucero:
    print(f"  T2  = {crucero['T2']:.1f} K")
    print(f"  T4  = {crucero['T4']:.1f} K")
    print(f"  w_net   = {crucero['w_net']:.1f} kJ/kg")
    print(f"  eta_th  = {crucero['eta_th']*100:.1f}%")
    print(f"  W_net   = {crucero['W_net']:.1f} kW")

# TODO 3b: Comenta: ¿por qué a T1=216 K (tropopausa) la eficiencia
#           es mayor que a T1=300 K al nivel del mar?
# RESPUESTA: ...La eficiencia térmica mejora a menores temperaturas ambiente porque un T1 más bajo reduce significativamente el trabajo que debe realizar el compresor (w_C). 
# Al requerir menos trabajo de compresión, se aprovecha una mayor porción del trabajo de la turbina, incrementando tanto el trabajo neto útil como la eficiencia térmica general del ciclo.
