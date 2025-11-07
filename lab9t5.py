# -*- coding: utf-8 -*-
"""
Created on Tue May 13 15:41:31 2025

@author: lim sweet ann
"""

import numpy as np
import matplotlib.pyplot as plt
import eng1014 as eng

#initialize table data
y = np.array([0,2,4,5,6,9])
H = np.array([0.5,1.3,1.25,1.8,1,0.25])
U = np.array([0.03,0.06,0.05,0.13,0.11,0.02])


y_array = np.arange(0, 9, 0.1)

#second-order polynormials
coeff_H = np.polyfit(y, H, 2)
coeff_UH = np.polyfit(y, U*H, 2)

#lambda functions for polynomials
H_fit = lambda y: coeff_H[0]*y**2 + coeff_H[1]*y + coeff_H[2]
UH_fit = lambda y: coeff_UH[0]*y**2 + coeff_UH[1]*y + coeff_UH[2]

a = 0
b = 9
n = 6


#plot graph
plt.figure(figsize=(8,6))
plt.plot(y, H, 'ro', label = "H vs Y")
plt.plot(y, U*H, 'bo', label = "U*H vs Y")


plt.plot(y_array, np.polyval(coeff_H, y_array), 'r', label = f"H(y)   = {coeff_H[0]:.2f} * y^2 + {coeff_H[1]:.2f} * y + {coeff_H[2]:.2f}")
plt.plot(y_array, np.polyval(coeff_UH, y_array), 'b', label = f"U*H(y) = {coeff_UH[0]:.2f} * y^2 + {coeff_UH[1]:.2f} * y + {coeff_UH[2]:.2f}")
plt.xlabel("y (m)")
plt.ylabel("H or U*H")
plt.title("H and UH against Distance from Channel Bank, y")
plt.legend(loc= "upper left")


#composite trapezoidal rule 
Ac_estimated = eng.comp_trap(H_fit, a, b, n)
Q_estimated = eng.comp_trap(UH_fit, a, b, n)

print("Composite Trapezoidal Rule using Second-Order Polynormials")
print(f"Ac estimated = {Ac_estimated:.6f} m²")
print(f"Q estimated = {Q_estimated:.6f} m³/s")


#integration using raw data
Ac_raw = eng.comp_trap_vector(y, H)
Q_raw = eng.comp_trap_vector(y, U * H)

print("Composite Trapezoidal Rule using Raw Data")
print(f"Ac = {Ac_raw:.6f} m²")
print(f"Q = {Q_raw:.6f} m³/s")
