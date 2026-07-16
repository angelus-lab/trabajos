"""
=============================================================
INGENIERÍA TÉRMICA — UNII  |  Clase 3  |  09 Marzo 2026
ACTIVIDAD PARA ENTREGA (sube tu solución a NEOLMS)
Tema: Radiación — G_s orbital, Planos paralelos, MLI
=============================================================
Guarda como:  actividad3_TuNombre.py
Sube en NEOLMS → Actividad 3
"""

import numpy as np
import matplotlib.pyplot as plt

SIGMA = 5.670e-8   # W/m²·K⁴
G_SOL_1UA = 1361.0 # W/m²  a 1 UA


# ─────────────────────────────────────────────
# EJERCICIO 1 — G_s variable con distancia al Sol
# ─────────────────────────────────────────────
# La irradiación solar varía como:  G_s(r) = 1361 · (1 UA / r)²
#
# Calcula T_equilibrio para:
#   Venus  r = 0.72 UA
#   Tierra r = 1.00 UA
#   Marte  r = 1.52 UA
#
# Usa: CubeSat con pintura blanca (alpha_s=0.25, eps=0.90)
#      Q_diss=5 W, A_proy=0.01 m², A_rad=0.06 m²
#      Sin albedo ni IR terrestre (lejos de Tierra)
#      Balance: alpha_s·G_s·A_proy + Q_diss = eps·sigma·A_rad·T^4
# ─────────────────────────────────────────────

alpha_s  = 0.25
eps      = 0.90
Q_diss   = 5.0
A_proy   = 0.01
A_rad    = 0.06

planetas = [
    ("Venus", 0.72),
    ("Tierra", 1.00),
    ("Marte",  1.52),
]

print("=== EJERCICIO 1: T_eq vs distancia al Sol ===")
for nombre, r_UA in planetas:
    # TODO 1a: Calcula G_s para este planeta
    G_s =  G_SOL_1UA * (1/r_UA)**2

    # TODO 1b: Calcula Q_in (solo solar + disipacion interna)
    Q_in =    alpha_s * G_s * A_proy + Q_diss

    # TODO 1c: Calcula T_equilibrio [K] y conviértela a [°C]
    T_K  =  (Q_in / (eps * SIGMA * A_rad))**0.25
    T_C  =  T_K - 273.15

    print(f"  {nombre:<8}  r={r_UA} UA  G_s={G_s:.0f} W/m²  T={T_C:.1f} °C")

# TODO 1d: ¿La T en Marte está dentro del rango de operación electrónica?
# RESPUESTA: ...
#La temperatura en Marte es -29.2 °C, por lo que NO está dentro del rango típico de operación electrónica de -20 °C a +60 °C. 
#Se requerirían calentadores eléctricos o una reducción del área radiante.

# ─────────────────────────────────────────────
# EJERCICIO 2 — Flujo neto entre planos paralelos
# ─────────────────────────────────────────────
# Dos planos paralelos infinitos:
#   T1 = 400 K,  eps1 = 0.8
#   T2 = 250 K,  eps2 = 0.9
#
# Fórmula:
#   q_12 = sigma·(T1^4 - T2^4) / (1/eps1 + 1/eps2 - 1)
#
# CON pantalla de radiación (eps3 = 0.05):
#   La resistencia total se duplica con la pantalla.
#   1/eps_eq = 1/eps1 + 1/eps2 - 1 + 2*(1/eps3 - 1) + (1/eps3 - 1)...
#   Para UNA pantalla:
#   q_pantalla = sigma·(T1^4 - T2^4) / (1/eps1 + 1/eps2 - 1 + 2*(1/eps3 - 1))
#La pantalla de radiación reduce el intercambio térmico radiativo en aproximadamente 36 veces
# ─────────────────────────────────────────────

T1   = 400.0   # K
eps1 = 0.8
T2   = 250.0   # K
eps2 = 0.9
eps3 = 0.05    # pantalla de radiación

# TODO 2a: Flujo SIN pantalla
q_sin =(T1**4 - T2**4) / (1/eps1 + 1/eps2 - 1)

# TODO 2b: Flujo CON UNA pantalla
# Resistencia total = 1/eps1 + 1/eps2 - 1 + 2*(1/eps3 - 1)
q_con =(T1**4 - T2**4)/ (1/eps1 + 1/eps2 - 1 + 2*(1/eps3 - 1))

print("\n=== EJERCICIO 2: Planos Paralelos ===")
print(f"  q sin pantalla = {q_sin:.2f} W/m²")
print(f"  q con pantalla = {q_con:.2f} W/m²")
# TODO 2c: ¿En qué factor se redujo el flujo?
print(f"  Factor reducción = {q_sin/q_con:.1f}x")


# ─────────────────────────────────────────────
# EJERCICIO 3 — Capas de MLI necesarias
# ─────────────────────────────────────────────
# Cada capa de Kapton: eps_capa = 0.05
# Queremos: eps_efectivo < 0.01
#
# Para N capas de MLI (N+1 superficies con la misma eps):
#   1/eps_ef = 2*N*(1/eps_capa - 1) + 1/eps1 + 1/eps2 - 1
#   Si eps1 = eps2 = eps_capa:
#   1/eps_ef ≈ (2*N + 1) * (1/eps_capa - 1)
#
# Despeja N mínimo para eps_ef < 0.01
# ─────────────────────────────────────────────

eps_capa = 0.05
eps_meta = 0.01   # objetivo

print("\n=== EJERCICIO 3: Capas de MLI ===")

# TODO 3a: Barrido de N (1 a 20) y encuentra el mínimo N
for N in range(1, 21):
    # TODO 3b: Calcula eps_ef para N capas
    eps_ef =  1 / ((2*N + 1) * (1/eps_capa - 1))
    if eps_ef is not None and eps_ef < eps_meta:
        print(f"  N mínimo = {N} capas  →  eps_ef = {eps_ef:.4f}")
        break

# TODO 3c: Comenta por qué el MLI es tan efectivo en el espacio
# RESPUESTA: ...es tan efectivo en el espacio porque introduce múltiples superficies de baja emisividad separadas por vacío. 
# Cada capa aumenta la resistencia radiativa al intercambio de calor, reduciendo drásticamente la emisividad efectiva del conjunto.
