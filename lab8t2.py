# -*- coding: utf-8 -*-
"""
Created on Tue May  6 13:04:11 2025

@author: lim sweet ann
"""

import numpy as np
import eng1014 as eng
import matplotlib.pyplot as plt

#initialize variables
a = 0.6
b = 1.5
c = 3.3
d = 4.1

#all angle in radian for calculation
xl = np.deg2rad(130)
xu = np.deg2rad(167)
xi = np.deg2rad(120)
pert = np.deg2rad(0.01)
precision = 1e-4

del2 = np.deg2rad(30)

#rfe
func = lambda del4: (d/a * np.cos(del4)) - (d/c * np.cos(del2)) + (((a**2)-(b**2)+(c**2)+(d**2))/(2*a*c)) - (np.cos(del2 - del4))

#find root using different function
xr1, num_iter1 = eng.bisection(func, xl, xu, precision)
print(f"Value of θ4 using bisection method: {np.rad2deg(xr1):.6g}°, number of iterations: {num_iter1}")

xr2, num_iter2 = eng.falseposition(func, xl, xu, precision)
print(f"Value of θ4 using false position method: {np.rad2deg(xr2):.6g}°, number of iterations: {num_iter2}")

xr3, num_iter3 = eng.modisecant(func, xi, pert, precision)
print(f"Value of θ4 using modified secant method: {np.rad2deg(xr3):.6g}°, number of iterations: {num_iter3}")


num_iterator = np.array([num_iter1, num_iter2, num_iter3])
methods = np.array(["Bisection", "False Position", "Modified Secant"])

#plot graph
plt.bar(methods, num_iterator, color = ["red", "green", "blue"])
plt.xlabel("Methods Used")
plt.ylabel("Number of Iterations")
plt.title("Number of Iterations Required for Each Method")
plt.show()

print("\nThe modified secant method requires the least number of iterations because it uses an approximation of the derivative to rapidly approach the root. However, bisection and false position method use bracketing, which has a slower convergence when the root is not centred between the bounds / function is flat.")