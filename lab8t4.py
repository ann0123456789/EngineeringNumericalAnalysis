# -*- coding: utf-8 -*-
"""
Created on Tue May  6 14:47:03 2025

@author: lim sweet ann
"""

import numpy as np
import eng1014 as eng
import matplotlib.pyplot as plt

#initialize variables needed
l = 600
w = 2
e = 78000
i = 12000

#y equation and derivatives
y = lambda x: (w/(120*e*i*l))*((-x**5)+(2*(l**2) * (x**3))-(x*l**4))
y_dev = lambda x: (w/(120*e*i*l))*((-5*x**4)+(2*(l**2) * (3*x**2))-(l**4))
dy2d2x = lambda x: (w/(120*e*i*l))*((-20*x**3)+(2*(l**2) * (6*x))) 


x_array = np.arange(0,l+0.001,0.01)
precision = 1e-6
guess1 = 300
guess2 = 550

# Find roots using user-defined newraph function
root1, iter1 = eng.newraph(y_dev, dy2d2x, guess1, precision)
root2, iter2 = eng.newraph(y_dev, dy2d2x, guess2, precision)

print(f"First root: {root1:.2f}, Second root: {root2:.2f}")

print(f"\nAs the second root ({root2:.2f}cm) is out of range (600cm),")
print(f"thus, the first root ({root1:.2f}) is choosen as the root in calculating maximum deflection.")

#max deflection
root_deflection = np.abs(y(root1))
print(f"The maximum deflection of -{root_deflection:.2f} cm occurs at {root1:.2f} cm.")

#plot for first subplot
plt.figure(figsize=(8,6))
plt.subplot(2,1,1)
plt.plot(x_array, y_dev(x_array), label = "Derivative of y")
plt.plot(root1, y_dev(root1), 'r*', label = "Choosen root")
plt.xlabel("x (cm)")
plt.ylabel("derivative of y")
plt.title("Derivative of y against x")
plt.legend(loc = "best")
plt.grid()

#plot for second subplot
plt.subplot(2,1,2)
plt.plot(x_array, y(x_array), label = "y")
plt.plot(root1, y(root1),'r*', label = "Maximum Deflection")
plt.xlabel("x (cm)")
plt.ylabel("y (cm)")
plt.title("y against x")
plt.legend(loc = "best")
plt.grid()

plt.tight_layout()