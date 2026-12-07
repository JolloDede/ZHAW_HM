# -*- coding: utf-8 -*-
"""
Created on Sun Nov 29 14:43:17 2020

Höhere Mathematik 1, Serie 11, Aufgabe 3 (Gerüst)

@author: knaa
"""
import numpy as np
import matplotlib.pyplot as plt


def mandelbrot(center, zoomFactor, detail=600):
    half_w = 1.35 / zoomFactor              #half width of the view (full view: x in [-2, 0.7])
    half_h = 1.4 / zoomFactor               #half height of the view (full view: y in [-1.4, 1.4])
    x_min = center[0] - half_w              #minimim value of x-interval
    x_max = center[0] + half_w              #maximum value of x-interval
    y_min = center[1] - half_h              #minimim value of y-interval
    y_max = center[1] + half_h              #maximum value of y-interval
    maxit = int(120 + 60 * np.log2(max(zoomFactor, 1)))

    a = np.linspace(x_min, x_max, detail, dtype=np.float64)  #define real axis [x_min, x_max]
    b = np.linspace(y_min, y_max, detail, dtype=np.float64)  #define imaginary axis [y_min, y_max]

    B = np.zeros((detail, detail))          #for color values n

    [x,y] = np.meshgrid(a, b)               #to create the complex plane with the axes defined by a and b
    C = np.array(x + y*1j, np.complex128)   #creating the plane
    Z = np.zeros(C.shape, np.complex128)    #initial conditions (first iteration), Z has same dimension as C
    for n in np.arange(1, maxit + 1):       #start iteration
        Z = Z**2 + C                        #calculating Z
        expl = np.where(np.abs(Z) > 2)      #finding exploded values (i.e. with an absolute value > 2)
        Z[expl] = 0                         #removing from iteration
        C[expl] = 0                         #removing from plane
        B[expl] = n                         #saving color value n

    B = B/np.max(B)                         #dividing by max value for correct color
    return B, [x_min, x_max, y_min, y_max]


zooms = [
    ((-0.65, 0.0),        1),
    ((-0.745, 0.11),      20),
    ((-0.7436, 0.1318),   300),
    ((0.282, 0.0105),     400),
    ((-1.25066, 0.02012), 200),
    ((-1.7549, 0.0),      60),
]

fig, axes = plt.subplots(2, 3, figsize=(15, 10))
for ax, (center, zoom) in zip(axes.flat, zooms):
    B, extent = mandelbrot(center, zoom)
    ax.imshow(B, extent=extent, origin='lower', interpolation='bilinear', cmap='magma')
plt.tight_layout()
plt.show()
