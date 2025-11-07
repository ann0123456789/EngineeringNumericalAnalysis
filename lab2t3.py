# -*- coding: utf-8 -*-
"""
Created on Thu Mar 20 15:28:57 2025

@author: ann
"""

import numpy as np
import matplotlib.pyplot as plt

t = np.arange(0,100.01,0.01)
x = np.sin(t)*((np.exp(np.cos(t)))-(2*np.cos(4*t))-((np.sin(t/12))**5))
y = np.cos(t)*((np.exp(np.cos(t)))-(2*np.cos(4*t))-((np.sin(t/12))**5))

plt.figure(figsize=(8,10))

#first subplot
plt.subplot(2,1,1)
plt.plot(x,y, color = "pink")
plt.xlabel("x")
plt.ylabel("y")
plt.title("The Butterfly")
plt.margins(0)



#second subplot
plt.subplot(2,1,2)
plt.plot(t,x, "r", label = "x")
plt.plot(t,y, "b", label = "y")
plt.xlabel("t")
plt.ylabel("Values")
plt.title("Time Evolution of the Butterfly Curve")
plt.legend(loc = "best")
plt.margins(0)

plt.tight_layout()
plt.show()

