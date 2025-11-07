# -*- coding: utf-8 -*-
"""
Created on Tue May 20 14:32:27 2025

@author: ann
"""

import numpy as np
import matplotlib.pyplot as plt
import eng1014 as eng

# initiate variables needed
k = 0.0015

dndt = lambda t, n: -k * n
tspan = np.array([0, 2500])
y0 = 10**4
h = 100

# perform different methods
t_euler, n_euler = eng.euler(dndt, tspan, y0, h)
t_heun, n_heun = eng.heun(dndt, tspan, y0, h)
t_mid, n_mid = eng.midpoint(dndt, tspan, y0, h)

# analytical solution
t_analytical = np.linspace(0, 2500, 1000)
analytic = y0 * np.exp(-k*t_analytical)

# plot graph
plt.figure(figsize=(8,6))
plt.plot(t_euler, n_euler, 'r--o', linewidth = 2, label = "Euler's Method")
plt.plot(t_heun, n_heun, 'b--d', linewidth = 2, label = "Heun Method")
plt.plot(t_mid, n_mid, 'g--x', linewidth = 2, label = "Midpoint Method")
plt.plot(t_analytical, analytic, 'k-', linewidth = 1, label = "Analytical Solution")
plt.ylabel('Number of Radioactive Nuclei')
plt.xlabel('Time (Years)')
plt.title("Radioactive Decay")
plt.legend(loc = 'best')


euler_2500 = n_euler[-1]
heun_2500 = n_heun[-1]
mid_2500 = n_mid[-1]

n2500 = np.array([euler_2500, heun_2500, mid_2500])
analytic_2500 = analytic[-1]

method = np.array(["Euler", "Midpoint", "Heun"])
# equation for percentage error
error = lambda esti: np.abs((esti - analytic_2500)/analytic_2500) * 100 


# print percentage error in structured format
header = np.array(["Method", "Error (%)", "N(2500)"])
print(f"{header[0]:<15} {header[1]:<15} {header[2]:<15}")

for e in range (len(method)):
    print(f"{method[e]:<15} {error(n2500[e]):<15.2f} {n2500[e]:<15.2f}")
