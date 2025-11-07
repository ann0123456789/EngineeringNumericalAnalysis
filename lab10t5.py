# -*- coding: utf-8 -*-
"""
Created on Tue May 20 15:03:51 2025

@author: ann
"""

import numpy as np
import matplotlib.pyplot as plt
import eng1014 as eng

# initialize variables needed
A = 1250
Q = 350

y0 = 0
tspan = np.array([0, 10])
h = 0.1

# constant outflow
dydt = lambda t, y: ((3*Q*(np.sin(t)**2)) - Q)/A

t_euler, y_euler = eng.euler(dydt, tspan, y0, h)

# Depth Dependent outflow
alpha = 150
dydt_not_constant = lambda t, y: ((3*Q*(np.sin(t)**2)) - (alpha * ((1+y)**1.5)))/A
t_euler2, y_euler2 = eng.euler(dydt_not_constant, tspan, y0, h)

# plot graph
plt.plot(t_euler, y_euler, label = "Constant Outflow")
plt.plot(t_euler2, y_euler2, label = "Depth Dependent Outflow")
plt.title("Storage Tank Depth Over Time")
plt.xlabel('Time (days)')
plt.ylabel('Depth (m)')
plt.legend(loc = "upper left")
plt.show()

                                                