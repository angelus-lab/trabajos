"""
=============================================================
INGENIERÍA TÉRMICA — UNII  |  Clase 5  |  23 Marzo 2026
ACTIVIDAD PARA ENTREGA (sube tu solución a NEOLMS)
Tema: Tobera adiabática, Ciclo Otto, Diesel y PME
=============================================================
Guarda como:  actividad5_TuNombre.py
Sube en NEOLMS → Actividad 5
"""

import numpy as np
import matplotlib.pyplot as plt

GAMMA = 1.4
cv    = 0.718   # kJ/(kg·K)
cp    = 1.005   # kJ/(kg·K)
R     = 0.287   # kJ/(kg·K)


# ─────────────────────────────────────────────
# EJERCICIO 1 — Tobera adiabática (Vol. de Control)
# ─────────────────────────────────────────────
# Vapor entra: h1 = 3 250 kJ/kg,  V1 = 50 m/s
# Sale:        h2 = 3 000 kJ/kg
#
# Balance SFEE (adiabática, sin trabajo de eje):
#   h1 + V1²/2 = h2 + V2²/2
#   → V2 = sqrt(2·(h1 - h2)·1000 + V1²)
#   (factor 1000 porque h en kJ/kg → J/kg)
# ─────────────────────────────────────────────

h1 = 3250.0   # kJ/kg
h2 = 3000.0   # kJ/kg
V1 = 50.0     # m/s

# TODO 1a: Calcula V2 [m/s]
#V2 = np.sqrt(2*(h1-h2)*1000 + V1**2)

#print("=== EJERCICIO 1: Tobera Adiabática ===")
#print(f"  Δh = {h1-h2:.1f} kJ/kg")
#print(f"  V1 = {V1:.1f} m/s")
#print(f"  V2 = {V2:.1f} m/s")

# TODO 1b: ¿Qué sucede con la energía cinética?
#           ¿En qué aplicaciones aeroespaciales se usan toberas?
# RESPUESTA: ...La entalpía se convierte en energía cinética, por lo tanto, la energía cinética del flujo aumenta considerablemente al disminuir su presión y temperatura a la salida de la tobera. 
# En la industria aeroespacial, este componente se emplea en motores a reacción, toberas de cohetes, escapes de motores turbofán y toberas De Laval supersónicas.


# ─────────────────────────────────────────────
# EJERCICIO 2 — Ciclo Otto completo
# ─────────────────────────────────────────────
# Datos: r=9, T1=310 K, P1=95 kPa, q_in=900 kJ/kg, gamma=1.4
#
# Procesos del ciclo Otto:
#   1→2 (isentrópico):  T2 = T1 · r^(gamma-1)
#                        P2 = P1 · r^gamma
#   2→3 (isocórico):    T3 = T2 + q_in/cv
#                        P3 = P2 · T3/T2
#   3→4 (isentrópico):  T4 = T3 · (1/r)^(gamma-1)
#   4→1 (isocórico):    q_out = cv · (T4 - T1)
#
# w_neto = q_in - q_out
# eta_th = 1 - 1/r^(gamma-1)
# ─────────────────────────────────────────────

r_otto = 9.0
T1_o   = 310.0   # K
P1_o   = 95.0    # kPa
q_in_o = 900.0   # kJ/kg

# TODO 2a: Proceso 1→2 (isentrópico)
T2_o =  T1_o * r_otto**(GAMMA-1)
P2_o =  P1_o * r_otto**GAMMA

# TODO 2b: Proceso 2→3 (isocórico, q_in a volumen constante)
T3_o =  T2_o + q_in_o / cv
P3_o = P2_o * (T3_o / T2_o)

# TODO 2c: Proceso 3→4 (isentrópico)
T4_o =  T3_o * (1/r_otto)**(GAMMA-1)

# TODO 2d: Calcula q_out, w_neto y eta_th
q_out_o =  cv * (T4_o - T1_o)
w_neto_o =  q_in_o - q_out_o
eta_o    =  1 - 1/r_otto**(GAMMA-1)

print("\n=== EJERCICIO 2: Ciclo Otto ===")
print(f"  T2={T2_o:.1f} K,  T3={T3_o:.1f} K,  T4={T4_o:.1f} K")
print(f"  w_neto = {w_neto_o:.1f} kJ/kg")
print(f"  eta_th = {eta_o:.4f}  ({eta_o*100:.2f}%)")


# ─────────────────────────────────────────────
# EJERCICIO 3 — Ciclo Diesel y comparación
# ─────────────────────────────────────────────
# Datos: r=16, rc=2.0, T1=300 K, P1=100 kPa
#
# Funciones del script de práctica:
#   eta_diesel(r, rc) ya está definida en practica_clase5.py
# ─────────────────────────────────────────────

def eta_otto(r, gamma=GAMMA):
    return 1.0 - r ** (-(gamma - 1))

def eta_diesel(r, rc, gamma=GAMMA):
    factor = (rc**gamma - 1.0) / (gamma * (rc - 1.0))
    return 1.0 - r ** (-(gamma - 1)) * factor

r_D  = 16.0
rc_D = 2.0

# TODO 3a: Calcula eta_Diesel y eta_Otto (mismo r=16)
eta_D =   eta_diesel(r_D, rc_D)
eta_O_16 =   eta_otto(r_D)

print("\n=== EJERCICIO 3: Diesel vs Otto (r=16) ===")
print(f"  eta_Diesel (r=16, rc=2) = {eta_D:.4f}  ({eta_D*100:.2f}%)")
print(f"  eta_Otto   (r=16)       = {eta_O_16:.4f}  ({eta_O_16*100:.2f}%)")
       
# TODO 3b: ¿Por qué Otto tiene mayor eta que Diesel al mismo r?
# RESPUESTA: ...A igual relación de compresión (r), el ciclo Otto domina en eficiencia frente al ciclo Diesel.


# ─────────────────────────────────────────────
# EJERCICIO 4 — PME del ciclo Otto vs r
# ─────────────────────────────────────────────
# Presión media efectiva (PME):
#   PME = w_neto / (v1 - v2)
#   v1 = R·T1/P1   v2 = v1/r
#   w_neto = eta_th * q_in   (con cv·ΔT o directo)
#
# Usa: P1=100 kPa, T1=300 K, q_in=1000 kJ/kg
# ─────────────────────────────────────────────

P1_pme = 100.0    # kPa
T1_pme = 300.0    # K
q_in_pme = 1000.0 # kJ/kg

v1_pme = R * T1_pme / P1_pme   # m³/kg  (R en kJ/(kg·K), P en kPa → m³/kg)
r_arr  = np.linspace(4, 18, 200)

PME_list = []
for r_val in r_arr:
    v2_val = v1_pme / r_val
    eta_v  = eta_otto(r_val)
    # TODO 4a: Calcula w_neto y PME
    w_neto_v =  eta_v * q_in_pme  [kJ/kg]
    pme_v    =  w_neto_v / (v1_pme - v2_val)  [kPa]
    PME_list.append(pme_v)

# TODO 4b: Gráfica PME vs r
fig, ax = plt.subplots(figsize=(7, 4))
# ax.plot(r_arr, PME_list, 'b-', lw=2)
ax.set_xlabel("Relación de compresión r")
ax.set_ylabel("PME [kPa]")
ax.set_title("Presión Media Efectiva — Ciclo Otto (q_in=1000 kJ/kg)")
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("otto_PME.png", dpi=150)
plt.show()
