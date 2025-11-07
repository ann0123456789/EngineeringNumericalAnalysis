# -*- coding: utf-8 -*-
"""
Created on Tue May  6 15:48:01 2025

@author: lim sweet ann
"""

import numpy as np
import eng1014 as eng
import matplotlib.pyplot as plt

#initialize variable
v0 = 22
y0 = 1.9
g = 9.81

catch_x = 41
catch_y = 0.85

angle = np.arange(0,70.01,0.01)

#rfe function
rfe = lambda angle: (np.tan(np.deg2rad(angle))*catch_x) - ((g/(2*(v0**2)*(np.cos(np.deg2rad(angle))**2))) * (catch_x**2)) + y0 - catch_y

#secant method for finding root
xi = 40
xi_1 = 50
precision = 1e-4
xr, num_iter = eng.secant(rfe, xi, xi_1, precision)

xi2 = 55
xr2, num_iter2 = eng.secant(rfe, xi2, xi_1, precision)


#plot for first subplot
plt.figure(figsize=(8,6))
plt.subplot(2,1,1)
plt.plot(angle, rfe(angle), 'k-', label = "RFE")
plt.plot(xr, rfe(xr), 'rd', label = f"Estimated root: {xr:.2f}")
plt.plot(xr2, rfe(xr2), 'bd', label = f"Estimated root: {xr2:.2f}")
plt.xlabel("Throwing Angle (°)")
plt.ylabel("y")
plt.title("Root Finding Equation vs Throwing Angle")
plt.legend(loc="best")

#find vertical distance
x = np.arange(0, catch_x + 0.01, 0.01)
y = lambda x, angle: (np.tan(np.deg2rad(angle)) * x) - ((g / (2 * v0**2 * np.cos(np.deg2rad(angle))**2)) * x**2) + y0

#plot for second subplot
plt.subplot(2,1,2)
plt.plot(x, y(x,xr), label = f"Angle 1: {xr:.2f}°")
plt.plot(x, y(x,xr2), label = f"Angle 2: {xr2:.2f}°")
plt.xlabel("Horizontal distance (m)")
plt.ylabel("Verticle distance (m)")
plt.title("Ball Trajectories")

plt.legend(loc = "best")
plt.tight_layout()
plt.show()

print(f"Based on the graph plotted, it is suggested to choose angle {xr:.2f}° as it has a lower trajectory that avoids hitting the roof.")