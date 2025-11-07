# -*- coding: utf-8 -*-
"""
Created on Tue May 20 13:57:05 2025

@author: ann
"""

import numpy as np
import matplotlib.pyplot as plt
import eng1014 as eng

#initialize variables needed
dydx = lambda x, y: (np.exp(((9*x)/(8*y) * np.sin(2*x)) + np.cos(y/2))) / (4*x*y)
xspan = np.array([20, 90])
y0 = 12.0
h = np.array([1.0,0.5,0.1])

# perform midpoint method
for i in range (len(h)):
    x_mid, y_mid = eng.midpoint(dydx, xspan, y0, h[i])
    # plot for each step size
    plt.plot(x_mid, y_mid, label = f"h = {h[i]}")

plt.title('Midpoint Method Solution of ODE with Different Step Size')
plt.xlabel('x')
plt.ylabel('y(x)')
plt.legend()
plt.show()