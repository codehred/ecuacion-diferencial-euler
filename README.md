# Ecuación diferencial separable y método de Euler

Este programa resuelve analíticamente una ecuación diferencial separable y compara su solución exacta con una aproximación numérica de Euler.

## Problema

Resolver la ecuación

\[
\frac{dy}{dt} = t(1+y^2), \qquad y(0)=0
\]

en el intervalo \(0 \leq t \leq 1\), usando el método de Euler con paso \(h=0.2\).

## Solución analítica por separación de variables

Separamos las variables:

\[
\frac{dy}{1+y^2} = t\,dt
\]

Integramos ambos lados:

\[
\arctan(y) = \frac{t^2}{2}+C
\]

Aplicando la condición inicial \(y(0)=0\), obtenemos \(C=0\). Por tanto, la solución exacta es

\[
y(t)=\tan\left(\frac{t^2}{2}\right)
\]

## Aproximación de Euler

Con \(f(t,y)=t(1+y^2)\), la fórmula de Euler es

\[
y_{n+1}=y_n+h f(t_n,y_n)
=y_n+h\,t_n(1+y_n^2)
\]

Se comienza en \(t_0=0,\ y_0=0\) y se realizan cinco pasos de tamaño \(0.2\) hasta \(t=1\). El programa muestra en una tabla las aproximaciones de Euler junto con los valores de la solución exacta.

## Ejecución

Requiere Python 3 y no utiliza paquetes externos. Desde esta carpeta, ejecuta:

```bash
python ec.py
```
