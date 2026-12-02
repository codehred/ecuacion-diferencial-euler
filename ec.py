"""Solución exacta y aproximación de Euler para una EDO separable."""

import math


def f(t, y):
    """Define la ecuación diferencial y' = t(1 + y^2)."""
    return t * (1 + y**2)


def solucion_exacta(t):
    """Solución de y' = t(1 + y^2), con y(0) = 0."""
    return math.tan(t**2 / 2)


def aproximar_euler(h=0.2):
    """Devuelve (t, y_Euler, y_exacta) desde t=0 hasta t=1."""
    t_inicio = 0.0
    t_final = 1.0
    if h <= 0:
        raise ValueError("El paso h debe ser positivo.")
    pasos = round((t_final - t_inicio) / h)
    if not math.isclose(pasos * h, t_final - t_inicio):
        raise ValueError("El paso h debe dividir exactamente el intervalo [0, 1].")

    t = t_inicio
    y = 0.0  # Condición inicial y(0) = 0
    resultados = [(t, y, solucion_exacta(t))]

    for paso in range(pasos):
        y += h * f(t, y)
        t = t_inicio + (paso + 1) * h
        resultados.append((t, y, solucion_exacta(t)))

    return resultados


if __name__ == "__main__":
    print("EDO: y' = t(1 + y^2), condición inicial: y(0) = 0")
    print(" t       Euler         Exacta")
    for t, y_euler, y_exacta in aproximar_euler():
        print(f"{t:3.1f}    {y_euler:10.6f}    {y_exacta:10.6f}")