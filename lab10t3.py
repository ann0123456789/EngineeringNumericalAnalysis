# -*- coding: utf-8 -*-
"""
Created on Tue May 20 14:10:30 2025

@author: ann
"""

import numpy as np
import matplotlib.pyplot as plt
import eng1014 as eng

# initiate variables needed 
dydt = lambda t, y: 2 * np.exp(t) - (5*y/2)
tspan = np.array([0, 4])
y0 = 3
h = np.array([1,0.65,0.5,0.10,0.0001])

# arrays for approximations of y(4)
y4 = np.zeros(np.size(h))

# perform Euler's method
for i in range (len(h)):
    t_euler, h_euler = eng.euler(dydt, tspan, y0, h[i])
    y4[i] = h_euler[-1]
    plt.plot(t_euler, h_euler, label = f"h = {h[i]}")


# step size 10**-5
h_analytic = 10**-5
t_euler_analytic, h_euler_analytic = eng.euler(dydt, tspan, y0, h_analytic)
y4_analytic = h_euler_analytic[-1]

# plot graph 
plt.plot(t_euler_analytic, h_euler_analytic, '-', label = f"h = {h_analytic}", linewidth = 3)
plt.xlabel('t')
plt.ylabel('y(t)')
plt.title("Euler's Method for Different Step Size")
plt.legend(loc = 'best')

# equation for percentage error
error = lambda esti: np.abs((esti - y4_analytic)/y4_analytic) * 100 

# print percentage error in structured format
header = np.array(["h", "% error"])
print(f"{header[0]:<15} {header[1]:<15}")

for j in range (len(h)):
    print(f"{h[j]:<15.1e} {error(y4[j]):<15.2f}")





